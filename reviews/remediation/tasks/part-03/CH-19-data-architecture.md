---
task_id: "CH-19-data-architecture"
file: "manuscript/part-03-diagram-selection/19-data-architecture.md"
part: "III"
phase: 2
current_words: 3989
target_words: 3400
grade: "C"
passes: "Pass A, Pass B, Pass C, Rule 7, Rule 8"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-19-data-architecture: Modelling Data Architecture

**File:** `manuscript/part-03-diagram-selection/19-data-architecture.md`
**Now:** 3989 words, grade C. **Target:** 3400 words.
**Run:** Pass A, Pass B, Pass C, Rule 7, Rule 8
**Part's exclusive job:** A decision procedure per architecture need that can return "no". No re-teaching of notation.

## Verdict from the review

**Part III's survival depends on this.** You chose to fix in place rather than dissolve the part, so every chapter here must earn its 4,000 words by doing something Parts II and VI do not. That one thing is a **decision procedure that can return "no"**.

A decision procedure has named inputs, a rule, a stopping condition, and at least one alternative rejected with reasons. Chapter 57 has one: *"Step 0. Name the decision... If you cannot, stop and run discovery instead of drawing"* and *"Add at most two complementary views, each with a written reason, then stop."* Chapter 58 has one: *"Deliberately excluded. C4 component diagrams, because the container view plus the code answers that question with less drift."*

Part III currently refuses to have one, explicitly: *"The table is not a ranking"* (Ch 16), *"The table is not a ranking"* (Ch 17), *"The table is not a maturity ladder"* (Ch 18), *"There is more than one defensible selection"* (Ch 19). Ten chapters of taxonomy with the ranking explicitly refused is a menu with the prices removed.

Delete every one of those refusals and replace it with a rule.

---

**Has the best worked example and the best exercise in Part III.** The payment-status example works, and the exercise question *"Can an Order use a price older than the current approved effective price?"* is one of only two exercises in the book that a reader can get wrong. Use it as the model for Rule 5 rewrites elsewhere.

Welded to topic coverage that stops around 2015 and duplicates six of Chapter 8's eight cheat-sheet rows. Newest substantive source: 2017. No data mesh, no lakehouse or medallion, no dimensional modelling or grain, no data vault, no CDC, no data contracts.

The chapter also contains the production note *"The figure is not marked `Approved`."*

## What to fix

1. **Merge the modern-topic gap with Chapter 8.** Chapter 8 owns data *structure* notation including dimensional modelling; Chapter 19 owns *architecture-level* selection: mesh versus centralised, lakehouse versus warehouse, contracts, CDC, lineage granularity. Split the additions accordingly and log in `CROSS-FILE-QUEUE.md`.
2. Delete the six cheat-sheet rows duplicated from Chapter 8 (Rule 8).
3. Keep the lineage-granularity rule, the ownership-versus-custody distinction and the payment-status worked example.
4. Build the decision procedure: ERD versus DFD versus lineage view versus dynamic view, with a rule. Chapter 19 already has the raw material in the sentence *"Use an ERD for structure, a DFD for movement and a sequence or dynamic view for ordered runtime interaction"*. Promote it to a rule with a stopping condition.
5. Delete 'The figure is not marked Approved' and the duplicated table header shared with Chapters 20, 21 and 22 (Rule 8).
6. Add sources dated after 2020.
7. Rule 12: first-person passage.

## Definition of done

- [ ] Data mesh, lakehouse, contracts and CDC have a position, here or in Chapter 8 by agreement.
- [ ] Zero cheat-sheet rows duplicated from Chapter 8.
- [ ] A decision procedure with a stopping condition.
- [ ] At least three sources dated 2020 or later.
- [ ] The price-effectivity exercise survives unchanged.

## Do not

- Do not re-teach notation. Part II owns it.
- Do not add a cheat-sheet table that duplicates a Part II chapter's cheat sheet (Rule 8).
