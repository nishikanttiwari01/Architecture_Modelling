---
task_id: "FM-03-table-of-contents"
file: "manuscript/00-front-matter/table-of-contents.md"
part: "Front matter"
phase: 1
current_words: 551
target_words: 900
grade: "D"
passes: "rewrite"
claimed_by: ""
claimed_at: ""
status: "open"
---

# FM-03-table-of-contents: Rebuild the table of contents after the Part V rename

**File:** `manuscript/00-front-matter/table-of-contents.md`
**Now:** 551 words, grade D. **Target:** 900 words.
**Run:** rewrite
**Part's exclusive job:** Front matter sells the book and tells the reader how to use it.

## Verdict from the review

All 63 links resolve and all 63 labels match their target's `title:` field, so nothing is technically broken. What the reader and every tool sees is this:

> `[39. Lending and Credit: Consumer, Mortgage, SME and Corporate](../part-05-bian-case-study/39-cross-border-payment-scenario.md)`

Two further defects: the appendices are the only entries with **no links at all**, and **Appendix G is listed as "Integrated End-to-End Scenarios and Practitioner Reference"**, which is the title of Chapter 56, while the file on disk is titled "Appendix G: BIAN Quick Reference".

## What to fix

1. Run after `GLOBAL-01`. Regenerate every Part V link from the new filenames.
2. Add links to all eight appendices.
3. **Resolve the Appendix G identity conflict.** The plan currently has an appendix duplicating a chapter. Decide: either Appendix G is the BIAN quick reference (recommended, and consistent with A to F being notation lookups) and the TOC label is wrong, or it is a practitioner reference and it duplicates Chapter 56 and should be dropped from the plan. Record the decision in `DECISIONS.md`.
4. Generate the file from disk with a script rather than by hand, and add that script to `scripts/` so it cannot drift again.
5. Add page-count or word-count hints per part so a reader can see the shape of the book.
6. **The book now has 64 chapters, not 63.** Chapter 64, *Modelling AI-Augmented Systems and Governing AI-Drafted Models*, closes Part VI (`CH-64`, DEC-047). Because the file is generated from disk, this needs no special handling here, but do not run the generator until `CH-64` has written the file, or the count silently reverts to 63. `BOOK_PLAN.md` also lists the chapters and needs the same addition.

## Definition of done

- [ ] Every link resolves and every filename describes its chapter.
- [ ] All eight appendices are linked.
- [ ] Appendix G's identity is resolved and recorded in `DECISIONS.md`.
- [ ] `scripts/generate-toc.py` exists and reproduces the file byte-for-byte.
- [ ] 64 chapters are listed, and `BOOK_PLAN.md` agrees.

## Do not

- Do not hand-maintain this file after the script exists.
