"""Replay the immediate transfer test from the pilot's saved model responses."""

import argparse
from collections import Counter
from hashlib import sha256
from itertools import product
import json
import math
from pathlib import Path
import sys


DATA = Path(__file__).resolve().parent / "data"


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def index_records(path, fields):
    records = {}
    with path.open(encoding="utf-8") as stream:
        for row in map(json.loads, stream):
            key = tuple(row[field] for field in fields)
            if key in records:
                raise ValueError(f"duplicate record in {path.name}: {key}")
            records[key] = row
    return records


def grade(text, key, measurement):
    """Malformed responses and explicit abstentions receive zero credit."""
    try:
        payload = json.loads(text)
    except ValueError:
        return 0
    if not isinstance(payload, dict):
        return 0
    if measurement == "numeric" and set(payload) != {"answer"}:
        return 0
    answer = payload.get("answer")
    if type(answer) not in (int, float) or not math.isfinite(answer):
        return 0
    return int(abs(answer - key) <= 0.000001)


def retrieval_draw(card, item_id):
    # Each policy and backbone for a card/item pair uses the same uniform draw.
    prefix = sha256(f"swarm1|{card}|{item_id}".encode()).digest()[:8]
    return int.from_bytes(prefix, "big") / 2**64


def prior(card, difficulty, cells):
    band = {"L": 0, "M": 1, "H": 2}[card]
    bucket = 0 if difficulty <= 2 else 1 if difficulty == 3 else 2
    return cells[band, bucket]


def exam_grades(records, bank, measurement):
    keys = {item["id"]: item["key"] for item in bank["pre"] + bank["post"]}
    return {
        key: grade(record["text"], keys[record["item"]], measurement)
        for key, record in records.items()
    }


def check_grades(lesson, bank, measurement):
    checks = lesson["checks"]
    if [check["item"] for check in checks] != [item["id"] for item in bank["checks"]]:
        raise ValueError("lesson has missing or out-of-order private checks")
    if [turn["slot"] for turn in lesson["turns"]] != list(range(1, 13)):
        raise ValueError("lesson has missing or out-of-order public turns")
    correct = Counter()
    for check, item in zip(checks, bank["checks"]):
        correct[item["skill"]] += grade(check["text"], item["key"], measurement)
    return correct


def cohort(model_id, cards, arms, bank, cells, exams, lessons, measurement):
    """Use the pretest to initialize each card and replay all of its matched arms."""
    totals = Counter()
    changed = 0
    switchable = 0
    checks_per_skill = Counter(item["skill"] for item in bank["checks"])
    for card in cards:
        pretest = Counter()
        for item in bank["pre"]:
            accessible = retrieval_draw(card, item["id"]) < prior(card, item["difficulty"], cells)
            cue = "available" if accessible else "partial"
            pretest[item["skill"]] += exams[model_id, card, item["id"], cue]

        evidence = {
            arm: check_grades(lessons[model_id, card, arm], bank, measurement)
            for arm in arms
        }
        for item in bank["post"]:
            skill = item["skill"]
            # Two pretest items per skill and two pseudo-observations at the fitted prior.
            baseline = (2 * prior(card, item["difficulty"], cells) + pretest[skill]) / 4
            n = checks_per_skill[skill]
            draw = retrieval_draw(card, item["id"])
            partial = exams[model_id, card, item["id"], "partial"]
            available = exams[model_id, card, item["id"], "available"]

            # Would grading this skill's checks all wrong vs all right flip the outcome?
            minimum = 2 * baseline / (2 + n)
            maximum = (2 * baseline + n) / (2 + n)
            switchable += partial != available and minimum <= draw < maximum

            scores = {}
            for arm in arms:
                probability = (2 * baseline + evidence[arm][skill]) / (2 + n)
                scores[arm] = available if draw < probability else partial
                totals[arm] += scores[arm]
            changed += sum(scores[arm] != scores["practice"] for arm in arms if arm != "practice")
    return totals, changed, switchable


def replay(measurement):
    materials = DATA / "materials"
    bank = read_json(materials / "swarm-assessment.json")
    models = read_json(materials / "swarm-models.json")["models"]
    cards = [c["id"] for c in read_json(materials / "swarm-prompts.json")["cards"]]
    policies = ["adaptive", "answer_only"] + [
        policy["id"] for policy in read_json(materials / "swarm-policies.json")
    ]
    arms = ["practice"] + policies
    cells = {
        (cell["band"], cell["difficulty"]): round(cell["p"], 6)
        for cell in read_json(DATA / "calibration" / "aggregate.json")["cells"]
    }
    folder = DATA / measurement
    lessons = index_records(folder / "checks-and-turns.jsonl", ("model", "card", "arm"))
    if set(lessons) != set(product((m["internal_id"] for m in models), cards, arms)):
        raise ValueError(f"incomplete or unrecognized lesson allocation in {measurement}")
    records = index_records(folder / "assessment-responses.jsonl", ("m", "card", "item", "cue"))
    exams = exam_grades(records, bank, measurement)
    expected_exams = len(models) * len(cards) * (len(bank["pre"]) + 2 * len(bank["post"]))
    if len(exams) != expected_exams:
        raise ValueError(f"expected {expected_exams} exam responses in {measurement}, got {len(exams)}")

    items_per_model = len(cards) * len(bank["post"])
    pairs_per_model = items_per_model * len(policies)
    changed_total = 0
    print(f"\n{measurement.upper()} | {len(lessons)} lessons")
    print("Student | Practice | Adaptive | Answer only | Distinct policy totals | Changed vs practice | All-wrong to all-right")
    for model in models:
        totals, changed, switchable = cohort(
            model["internal_id"], cards, arms, bank, cells, exams, lessons, measurement
        )
        changed_total += changed
        distinct = len({totals[arm] for arm in policies})
        print(f"{model['name']} | {totals['practice']}/{items_per_model} | "
              f"{totals['adaptive']}/{items_per_model} | {totals['answer_only']}/{items_per_model} | "
              f"{distinct} | {changed}/{pairs_per_model} | {switchable}/{items_per_model}")
        for arm in policies:
            if totals[arm] != totals["practice"]:
                print(f"  {arm}: {totals[arm]}/{items_per_model}")
    print(f"Changed matched grades: {changed_total}/{pairs_per_model * len(models)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--format", choices=("both", "numeric", "original"), default="both",
                        help="assessment format to replay (default: both)")
    args = parser.parse_args()
    formats = ("numeric", "original") if args.format == "both" else (args.format,)
    try:
        for measurement in formats:
            replay(measurement)
    except (OSError, KeyError, ValueError) as error:
        sys.exit(f"Replay failed: {error}")


if __name__ == "__main__":
    main()
