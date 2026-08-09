---
task_id: "CH-22-transformation-migration"
file: "manuscript/part-03-diagram-selection/22-transformation-migration.md"
part: "III"
phase: 2
current_words: 3045
target_words: 3200
grade: "D+"
passes: "Pass A, Pass B, Pass C, Rule 7, Rule 8"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-22-transformation-migration: Modelling Transformation and Migration

**File:** `manuscript/part-03-diagram-selection/22-transformation-migration.md`
**Now:** 3045 words, grade D+. **Target:** 3200 words.
**Run:** Pass A, Pass B, Pass C, Rule 7, Rule 8
**Part's exclusive job:** A decision procedure per architecture need that can return "no". No re-teaching of notation.

## Verdict from the review

**Part III's survival depends on this.** You chose to fix in place rather than dissolve the part, so every chapter here must earn its 4,000 words by doing something Parts II and VI do not. That one thing is a **decision procedure that can return "no"**.

A decision procedure has named inputs, a rule, a stopping condition, and at least one alternative rejected with reasons. Chapter 57 has one: *"Step 0. Name the decision... If you cannot, stop and run discovery instead of drawing"* and *"Add at most two complementary views, each with a written reason, then stop."* Chapter 58 has one: *"Deliberately excluded. C4 component diagrams, because the container view plus the code answers that question with less drift."*

Part III currently refuses to have one, explicitly: *"The table is not a ranking"* (Ch 16), *"The table is not a ranking"* (Ch 17), *"The table is not a maturity ladder"* (Ch 18), *"There is more than one defensible selection"* (Ch 19). Ten chapters of taxonomy with the ranking explicitly refused is a menu with the prices removed.

Delete every one of those refusals and replace it with a rule.

---

"Structurally the tidiest chapter in the part and the emptiest on content: a migration chapter with no migration patterns in it."

**No strangler fig.** The word appears twice in the whole manuscript, in Chapters 30 and 53, not here. No 6 Rs. No expand-contract (zero occurrences book-wide). No canary or blue-green (one each, in Part V).

And there is a **factual contradiction with Chapter 58** about whether ArchiMate 4 normatively defines `Plateau` and `Work Package`. Chapter 7 also states that ArchiMate 4 removed the `Gap` element, while this chapter uses "Gap analysis" as a section heading.

## What to fix

1. **Add the migration patterns**, worked, not named: strangler fig with the routing facade and the partitioning decision (by BIN range, sort code, product code, customer segment); expand-contract; branch by abstraction; dual-write with its risks; shadow traffic; blue-green; canary. Coordinate with Chapter 30, which must not repeat them; agree in `CROSS-FILE-QUEUE.md` that **Chapter 22 owns the pattern catalogue and Chapter 30 owns governing a real cutover.**
2. **Add the 6 Rs**, reconciled with Chapters 20 and 58.
3. **Resolve the ArchiMate 4 contradiction with Chapter 58** and with Chapter 7's `Gap` removal claim. One answer, applied in all three chapters, sourced to C260. Then rename the 'Gap analysis' heading if the element is gone.
4. Build the decision procedure: current/transition/target views versus roadmap versus wave plan versus plateau view, with a rule and a rejected alternative.
5. Delete the duplicated table header shared with Chapters 19, 20 and 21 (Rule 8).
6. Zero uses of 'you'. Rule 9.
7. Rule 12: first-person passage. Hook: a transition state that became permanent.

## Definition of done

- [ ] Strangler fig, expand-contract, dual-write, shadow traffic, blue-green and canary are all taught with mechanism, not just named.
- [ ] The 6 Rs are present.
- [ ] The ArchiMate 4 contradiction is resolved and consistent across Chapters 7, 22 and 58.
- [ ] A decision procedure with a stopping condition.

## Do not

- Do not re-teach notation. Part II owns it.
- Do not add a cheat-sheet table that duplicates a Part II chapter's cheat sheet (Rule 8).
