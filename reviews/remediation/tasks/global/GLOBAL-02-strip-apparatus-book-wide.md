---
task_id: "GLOBAL-02-strip-apparatus-book-wide"
file: "manuscript/**/*.md"
part: "Global"
phase: 1
current_words: 51722
target_words: 29000
grade: "blocking"
passes: "Pass A"
claimed_by: ""
claimed_at: ""
status: "open"
---

# GLOBAL-02-strip-apparatus-book-wide: Strip production apparatus from all 63 chapters

**File:** `manuscript/**/*.md`
**Now:** 51722 words, grade blocking. **Target:** 29000 words.
**Run:** Pass A
**Part's exclusive job:** Cross-cutting repository and manuscript integrity.

## Verdict from the review

51,722 words, 20.5% of the manuscript, are sections that serve the author's workflow rather than the reader. Every chapter opens with six scaffolding sections before a word of content. Readers are asked to tick `[ ] FIG-29-01 remains no further than Review pending author approval` and `[ ] Terminology, links, structure, diagrams and word count pass repository checks`.

## What to fix

1. Apply **Pass A** from `00-MASTER-PLAN.md` to every file under `manuscript/`, chapter by chapter, one commit per chapter.
2. Apply **Rule 1**: grep the whole manuscript for production vocabulary and remove every reader-facing hit. The word list is in the master plan.
3. Apply **Rule 5** to the four surviving end sections in every chapter.
4. Fix the 36 curly quotation marks and apostrophes, including in `manuscript/00-front-matter/title.md`.
5. Re-run `python scripts/word-count.py` and update the per-chapter targets in `BOOK_PLAN.md` to the post-strip figures.

## Definition of done

- [ ] `grep -rn '^## Required models and artefacts\|^## Source requirements\|^## Drafting notes\|^## Deferred work\|^## Planned chapter structure\|^## Completion checklist\|^## Reader outcomes\|^## Chapter purpose\|^## Worked examples$' manuscript/` returns nothing.
- [ ] No review checklist item mentions registration, approval, word count, terminology checks or figure status.
- [ ] Zero curly quotes remain.
- [ ] Apparatus word count is at or below 29,000.

## Do not

- Do not delete `## Key takeaways`, `## Practical exercise`, `## Review checklist` or `## References and further reading`. Rewrite them per Rule 5.
- Do not delete content sections that merely look like apparatus. `## Common mistakes` is reader-facing and stays, though Rule 7 reshapes it.
