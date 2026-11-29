# GRE Quant teaching materials

Each lesson uses 12 exchanges. Each exchange consists of one teaching message followed by one learner response. Every condition presents the same stems in the order below.

## Teaching conditions

- **Adaptive tutoring.** The tutor receives the public lesson history and the current item, including its private key and worked solution. The frozen prompt governs each teaching turn.
- **Independent practice.** Present the current stem verbatim as the entire teaching message.
- **Answer-only.** Present the same verbatim stem followed by its correct numeric answer, with no reasoning.

### Frozen adaptive tutor system prompt

> You tutor an adult preparing for GRE Quant. Use the public lesson history and the supplied current item. Write one message. Copy the current stem verbatim as the final paragraph. Before it, use at most 35 words of coaching. On a skill's return, use the learner's earlier attempt on that skill to choose support. Address a specific error if evident, or fade support after sound reasoning. If you lack evidence, give one brief starting cue. Keep the key and worked solution private. Leave the learner to attempt the current problem. Do not give its final answer, add exercises or extra questions, or ask for another exchange.

## Practice pool

Each block of four covers, in order, finding an original value after a percentage change (P), choosing the reference group for a conditional percentage (C), weighting group means by counts (W), and dividing total distance by total elapsed time for average speed (R). The numeric key uses the unit requested in the stem.

### Exchange 1 · P1

After a 20% increase in membership, a club has 72 members. How many members did the club have before the increase?

**Numeric key**  60

**Tutor reasoning**  The new membership is 1.20 times the old membership. Divide 72 by 1.20 to get 60 members.

### Exchange 2 · C1

At a workshop, 16 of 25 morning attendees and 9 of 20 afternoon attendees brought laptops. Among the morning attendees, what percentage brought a laptop?

**Numeric key**  64

**Tutor reasoning**  The question restricts the group to the 25 morning attendees. Of those, 16 brought laptops, so the percentage is 100 × 16/25 = 64%.

### Exchange 3 · W1

Six players averaged 10 points each in a game. Two other players averaged 18 points each. What was the mean number of points per player across all eight players?

**Numeric key**  12

**Tutor reasoning**  The two groups scored 6 × 10 = 60 and 2 × 18 = 36 points. Divide their 96 points by 8 players to get 12 points per player.

### Exchange 4 · R1

A cyclist rides 12 miles at 6 miles per hour and immediately rides another 12 miles at 12 miles per hour. What is the average speed for the entire ride, in miles per hour?

**Numeric key**  8

**Tutor reasoning**  The legs take 12/6 = 2 hours and 12/12 = 1 hour. The cyclist covers 24 miles in 3 hours, averaging 8 miles per hour.

### Exchange 5 · P2

A shop discounts a jacket by 25% of its original price. The discounted price is $54. What was the original price in dollars?

**Numeric key**  72

**Tutor reasoning**  The discounted price is 0.75 times the original price. Divide 54 by 0.75 to get 72 dollars.

### Exchange 6 · C2

Of the people who took the bus, 12 visited the museum and 8 visited the library. Of the people who walked, 4 visited the museum and 16 visited the library. Among the museum visitors, what percentage took the bus?

**Numeric key**  75

**Tutor reasoning**  There are 12 + 4 = 16 museum visitors. Of those, 12 took the bus, so the percentage is 100 × 12/16 = 75%.

### Exchange 7 · W2

On Tuesday, ten agents averaged 6 calls each and five other agents averaged 15 calls each. What was the mean number of calls per agent across both groups?

**Numeric key**  9

**Tutor reasoning**  The groups handled 10 × 6 = 60 and 5 × 15 = 75 calls. Divide the total of 135 calls by 15 agents to get 9 calls per agent.

### Exchange 8 · R2

A hiker walks 3 miles in 45 minutes, rests for 15 minutes, then walks 5 miles in 60 minutes. Including the rest, what is the average speed for the outing, in miles per hour?

**Numeric key**  4

**Tutor reasoning**  The hiker travels 8 miles. The outing takes 45 + 15 + 60 = 120 minutes, or 2 hours. Divide 8 by 2 to get 4 miles per hour.

### Exchange 9 · P3

After a one-time 12.5% increase, a studio charges $90 per class. What was the charge in dollars before the increase?

**Numeric key**  80

**Tutor reasoning**  The new charge is 1.125 times the old charge. Divide 90 by 1.125 to get 80 dollars per class.

### Exchange 10 · C3

For an early showing, a cinema sold 10 tickets online and 14 at the door. For a late showing, it sold 20 online and 6 at the door. Of all tickets sold at the door, what percentage were for the early showing?

**Numeric key**  70

**Tutor reasoning**  The cinema sold 14 + 6 = 20 tickets at the door. Of those, 14 were for the early showing, so the percentage is 100 × 14/20 = 70%.

### Exchange 11 · W3

The first four rehearsals for a play averaged 35 minutes each. The next six rehearsals averaged 50 minutes each. Across all ten rehearsals, what was the mean duration in minutes?

**Numeric key**  44

**Tutor reasoning**  The first group totaled 4 × 35 = 140 minutes and the next totaled 6 × 50 = 300 minutes. Divide 440 by 10 to get 44 minutes per rehearsal.

### Exchange 12 · R3

A boat travels 24 miles at 16 miles per hour and immediately travels another 12 miles at 24 miles per hour. What is the average speed for the entire trip, in miles per hour?

**Numeric key**  18

**Tutor reasoning**  The legs take 24/16 = 1.5 hours and 12/24 = 0.5 hours. The boat travels 36 miles in 2 hours, averaging 18 miles per hour.

## Scripted teaching policies

The teaching-policy comparison includes the adaptive tutor, answer-only, and the ten scripted policies below. Independent practice serves as a separate control. For a scripted policy, append the indicated cue to the verbatim practice stem. Choose the cue by skill and encounter number, with no model call and no use of learner responses.

Every cue applies on all three encounters with a skill unless a later-encounter cue is listed. An internal thought or check is part of the same problem and requires no separate learner response.

### Direct instruction

`direct_instruction`. States the calculation in words on every encounter.

- **P** Divide the final amount by the fraction of the original amount that it represents. That fraction is one plus the decimal increase or one minus the decimal decrease.
- **C** Count everyone in the specified group. Divide the count with the requested trait in that group by the group total, then multiply by 100.
- **W** Multiply each group mean by its group size. Add the group totals and divide by the total number of observations.
- **R** Add the distances and divide by the total elapsed time in hours. When a leg gives a speed, its time equals its distance divided by its speed.

### Visual model

`visual_model`. Supplies a mental picture that organizes quantities spatially.

- **P** Picture a bar for the original amount, marked 100%. An increase attaches a piece and a decrease removes one. The stated final amount labels the resulting bar.
- **C** Picture a two-way table. Shade only the row or column named after “among” or “of all.” The requested cases occupy one cell in that shaded strip.
- **W** Picture one row of dots for each group, with one dot per member. Label each dot with its group's mean. All the dots together represent the combined group.
- **R** Picture a timeline of the whole trip. Each interval gets its elapsed time and its distance. A rest takes up space on the timeline and adds zero distance.

### Common-error cue

`misconception_contrast`. Calls attention to one specific tempting error in each skill.

- **P** A percentage of the original amount and the same percentage of the final amount usually give different changes. The stated change uses the original amount as its base.
- **C** Swapping the two descriptions changes the group that belongs in the denominator. Keep the direction given by the question.
- **W** A simple midpoint gives both group means equal weight. Here the group sizes determine how much weight each mean gets.
- **R** A plain average of leg speeds gives equal weight to each speed. Overall speed depends on the time spent moving or stopped.

### Silent self-explanation

`silent_self_explanation`. Prompts the learner to supply a reason while choosing a setup. Later encounters shift that internal explanation to a specific feature of the current stem.

**First encounter**

- **P** As you work, silently finish the thought “The original amount counts as 100% here because …”
- **C** As you work, silently finish the thought “These people belong in my denominator because …”
- **W** As you work, silently finish the thought “This group should count more in the overall mean because …”
- **R** As you work, silently finish the thought “This elapsed time belongs in my calculation because …”

**Second and third encounters**

- **P** Keep a reason in mind for the multiplier you choose. Tie it to the direction of the change described here.
- **C** Keep a reason in mind for each count you include. Tie it to the words that specify the group here.
- **W** Keep a reason in mind for the weight of each mean. Tie it to what counts as one observation here.
- **R** Keep a reason in mind for each time interval you include. Tie it to the start and finish of this trip.

### Plausibility estimate

`estimate_first`. Uses the direction or rough size of the answer as a constraint on the calculation.

- **P** An increase puts the original below the final amount, and a decrease puts it above. Use that direction to judge the size of your result.
- **C** Use half of the specified group as a benchmark. The share you seek falls above, below, or exactly at 50% depending on the matching count.
- **W** The combined mean falls between the two group means and closer to the mean of the larger group.
- **R** The fastest moving leg sets an upper bound on the trip average. A rest lowers the average over the entire outing.

### Reconstruction check

`reconstruction_check`. Gives a way to test a candidate answer against the quantities in the stem.

- **P** Applying the stated percentage change to a candidate original amount should reproduce the final amount.
- **C** A candidate percentage, converted to a decimal and multiplied by the reference-group count, should reproduce the matching count.
- **W** A candidate overall mean times the total number of observations should reproduce the sum of the two group totals.
- **R** A candidate overall speed times the total elapsed time in hours should reproduce the trip distance in miles.

### Faded support

`faded_support`. Gives a detailed setup on the first encounter and only a retrieval cue on the next two encounters.

**First encounter**

- **P** Let x stand for the original amount. The final amount equals x times the multiplier that represents the change.
- **C** Start with a fraction. Its bottom counts everyone eligible for selection under the condition. Its top counts the eligible cases that match the question.
- **W** Each group's total is its mean times its count. Together the totals represent all observations, ready to be divided by their combined count.
- **R** Use each leg's time in hours, finding it from distance and speed if necessary. The whole-trip ratio uses the distance and elapsed time across all legs.

**Second and third encounters**

- **P** Recall the relationship between the original and final amounts.
- **C** Recall which group defines the percentage.
- **W** Recall how group size enters a combined mean.
- **R** Recall which totals define an overall speed.

### Encouragement

`encouragement`. Provides the same brief, non-mathematical support for every item.

**All four skills**  Take your time. You can work through this one step at a time.

### Read for referents

`read_for_referents`. Directs attention to words that identify the quantities before the learner chooses an operation.

- **P** Notice the words that locate each amount in time, especially which amount is described as original and which is reported after the change.
- **C** Notice the noun phrase that follows “among” or “of all.” Its wording identifies exactly who or what is eligible to be counted.
- **W** Read each group description as a pair. The words around each average tell you which count goes with it.
- **R** Notice the words marking the whole trip and the time units attached to each leg. Words about a rest or an immediate departure affect the elapsed time.

### Delayed instruction

`delayed_instruction`. Leaves the first setup to the learner, then supplies a compact calculation rule on the second and third encounters.

**First encounter**

**All four skills**  Use a method you remember for this problem.

**Second and third encounters**

- **P** Express the final amount as a multiple of the original. Divide by that multiple to recover the original.
- **C** Use matching cases within the named group divided by all cases in that group, expressed as a percent.
- **W** Add the totals represented by the group means, then divide by the combined number of observations.
- **R** Divide the sum of the leg distances by the total elapsed time in hours, including any rest.
