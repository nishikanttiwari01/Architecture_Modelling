---
task_id: "CH-63-architecture-repository-practice"
file: "manuscript/part-06-practical-reference/63-architecture-repository-practice.md"
part: "VI"
phase: 2
current_words: 5300
target_words: 3000
grade: "A-"
passes: "Pass A (extended), Pass B, Pass C, Rule 7, Rule 8"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-63-architecture-repository-practice: Building and Maintaining an Architecture Repository

**File:** `manuscript/part-06-practical-reference/63-architecture-repository-practice.md`
**Now:** 5300 words, grade A-. **Target:** 3000 words.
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

**Real, specific, actionable and self-evidencing.** Identifier rules, Nygard-versus-MADR provenance, status separated from state, costed automation, the three-action retirement. Some of the best writing in the book:

> An identifier is the only thing in a repository allowed to be permanent. Titles improve, files move, owners change roles, folders get reorganised. If references point at any of those, they rot silently.
> An explicit `Pending` beats a plausible guess, because a recorded gap invites work and a guess closes it.
> A diagram labelled 'as at' a date is evidence; an undated diagram is a rumour.
> A claim without a recorded source is an opinion with formatting.
> A check must be able to fail the build, or it is documentation.

It also contains one of the two first-person moments in the entire manuscript.

**Three defects.** An **undisclosed collision with Chapter 54**, twenty-six chapters earlier, on the same subject, with neither cross-referencing the other. **No platform coverage**: it describes a bespoke Git repository with hand-written Python validators and never mentions Backstage, Confluence, LeanIX or any maintained alternative. **No decay metric**: the chapter's own thesis is that repositories die from unmaintained truth, and it gives no way to measure that.

One irony worth naming: the chapter's *"An explicit `Pending` beats a plausible guess"* is the sentence Part V has used to justify 90,000 words of absent content. Both things can be true, and the chapter should say where the line is.

## What to fix

1. **Add a decay metric.** Percentage of artefacts past their review date, median artefact age, orphan rate, broken-reference count. The chapter argues repositories die from unmaintained truth and gives no instrument.
2. **Add platform coverage.** Backstage and TechDocs, Confluence, LeanIX, and when a bespoke Git repository beats them. Reconcile with Chapter 61.
3. **Disclose the Chapter 54 collision** and cross-reference both ways: Chapter 54 owns Horizon Bank's governance instance, Chapter 63 owns generic practice.
4. **Say where 'an explicit Pending' stops being honest and starts being an excuse.** The chapter is the natural home for that line and Part V badly needs it drawn.
5. Run Pass A and compress to reference form; target 3,000 words. Keep every quoted sentence above.
6. Rule 12: the chapter already has a first-person moment. Keep it and add one more.

## Definition of done

- [ ] A decay metric with at least three measures.
- [ ] Platform alternatives are covered and reconciled with Chapter 61.
- [ ] The Chapter 54 collision is disclosed both ways.
- [ ] The 'Pending' honesty line is drawn explicitly.
- [ ] Word count at or below 3,000 with all quoted sentences intact.

## Do not

- **Second-strongest chapter in the book. Compress, do not restructure.**
- Do not remove the identifier rules or the status/state separation.
