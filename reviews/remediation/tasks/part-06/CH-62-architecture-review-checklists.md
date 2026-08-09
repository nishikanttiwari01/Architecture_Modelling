---
task_id: "CH-62-architecture-review-checklists"
file: "manuscript/part-06-practical-reference/62-architecture-review-checklists.md"
part: "VI"
phase: 2
current_words: 4446
target_words: 2600
grade: "C+"
passes: "Pass A (extended), Pass B, Pass C, Rule 7, Rule 8"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-62-architecture-review-checklists: Architecture Review Checklists

**File:** `manuscript/part-06-practical-reference/62-architecture-review-checklists.md`
**Now:** 4446 words, grade C+. **Target:** 2600 words.
**Run:** Pass A (extended), Pass B, Pass C, Rule 7, Rule 8
**Part's exclusive job:** Lookup form only. Tables, matrices, decision trees. No teaching apparatus.

## Verdict from the review

**Part VI is a reference in name and an essay in form.** 53% continuous prose, 14.5% tabular, with the full teaching apparatus of a chapter in every one of its seven chapters: six scaffolding sections, reader outcomes, a practical exercise with a model answer, and a review checklist.

The genuinely reference-shaped material is the seven `## Quick-reference summary` sections, about 2,500 words. The other 30,000 are the essay that generated them.

**About 45% of Part VI, roughly 14,500 words, restates material the reader already has.** Not by copy-paste. Measured 4-gram overlap is 0.3% to 3.0%. It is *re-derivation*, which is worse: two competing statements of the same rule that now have to be reconciled rather than deduplicated.

## What every Part VI chapter must now do

1. **Lose the teaching apparatus entirely.** Pass A applies, and in Part VI it also removes `## Practical exercise` and the "A strong answer... A weak answer..." device, which appears seven times. A reference section does not set homework.
2. **Convert prose to tables.** Target at least 50% tabular. If a rule can be a row, it is a row.
3. **Cut every re-derivation and cross-reference instead.** The chapter that owns the material under the one-job-per-part contract keeps it in full.
4. **Feed the appendices.** The ~19,000 words removed from Part VI are the raw material for Appendices A to H. Do not discard them; move them. See `tasks/appendices/`.
5. **Cut `rather than`.** It appears **75 times in 32,464 words**, roughly once every 430 words. Individually each construction is good; collectively the reader predicts the second half of every sentence. Halve it.

---

## This chapter

The severity model (S1 to S4), the explicit definition of blocking, the ATAM risk-theme synthesis and the worked example with governed identifiers are new, excellent, and **better than Chapter 28's treatment of the same subject**. *"Thirty styling comments would not have been a review"* is the right closing line.

**But its 68 items restate the checklists of nine chapters**, mapping one-to-one onto Chapters 3, 14, 16, 18 to 22, 29 and 30. The book already delivers **625 checklist items across 63 chapters**; this chapter adds 68 more. Many of the earlier ones are contaminated with production QA.

**A checklist chapter with reader outcomes and a homework exercise is the wrong form.**

**The lifecycle table has an off-by-one error.** The "should already have happened" column counts up mechanically: "All seven above" where eight reviews are due, then "All eight above", then "All nine".

## What to fix

1. **Fix the off-by-one in the lifecycle table.** Count the actual rows.
2. **Do not fix 625 bad checklists with a 69th list.** Under the one-job-per-part contract, this chapter owns the *severity model, the blocking definition, the synthesis method and the attendee model*. The per-domain checklists move to Appendix A and to the in-chapter checklists that Rule 5 is already rewriting. Cut the 68 items to the roughly 20 that are genuinely cross-cutting.
3. **Split the job with Chapter 28** explicitly: Chapter 28 owns running the review as an event; Chapter 62 owns the machinery. Add a one-line pointer in both.
4. Run Pass A. Remove reader outcomes and the exercise.
5. Convert to tabular reference form; target 2,600 words.
6. Rule 12: first-person passage. Hook: a review whose forty comments should have been three themes.

## Definition of done

- [ ] The lifecycle table counts correctly.
- [ ] At most 25 checklist items, all cross-cutting.
- [ ] The severity model, blocking definition and synthesis method survive in full.
- [ ] A one-line Chapter 28 pointer exists in both chapters.
- [ ] Word count at or below 2,600.

## Do not

- Do not lose the S1 to S4 severity model or the blocking definition. They are the best review machinery in the book.
- Do not keep the exercise.
