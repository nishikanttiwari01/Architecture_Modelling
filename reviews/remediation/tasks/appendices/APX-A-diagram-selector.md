---
task_id: "APX-A-diagram-selector"
file: "manuscript/appendices/appendix-a-diagram-selector.md"
part: "Appendices"
phase: 3
current_words: 0
target_words: 1800
grade: "F"
passes: "write from source material"
claimed_by: ""
claimed_at: ""
status: "open"
---

# APX-A-diagram-selector: Appendix A: One-Page Diagram Selector

**File:** `manuscript/appendices/appendix-a-diagram-selector.md`
**Now:** 0 words, grade F. **Target:** 1800 words.
**Run:** write from source material
**Part's exclusive job:** One-page notation lookups and the glossary/source index. Assembled by cutting from Part VI.

## Verdict from the review

**All eight appendices are unwritten.** 1,129 words total, 203 of them section headings, and **47 repetitions of one line**:

> Build this quick-reference section after the corresponding main chapter is stable.

Zero prose. The main chapters have been stable for months.

## Why this is a blocking defect

The subtitle promises *"...and Essential Architecture Techniques"*. `how-to-use-this-book.md` tells the working architect to use Part III and Part VI as references. But the actual reference, the thing a reader opens at a desk mid-meeting without reading a chapter, is Appendices A to H. Part VI at 32,464 words of 53%-prose chapters cannot do that job and was never going to.

Three consequences:

1. **Chapter 57 and Appendix A are the same artefact at different lengths, and the wrong one was written.** Chapter 57 says it *"works alone: a reader with a meeting tomorrow and no time for Parts II and III should still choose well."* That reader needs one page. They got 4,549 words.
2. **The book has no notation lookup for any notation in its own subtitle.** For a beginner's handbook this is close to disqualifying. It is the single most-used page in every competing title.
3. **There is no glossary and no source index**, in a book that uses bracketed source keys like `[OMG-UML]` and `[OPEN-GROUP-ARCHIMATE-4]` in all 63 chapters and resolves them nowhere.

## How to build these

**By cutting from Part VI and Part II, not by writing new prose.** The raw material is already in the manuscript. Each appendix is 2 to 4 pages of assembly. Run these tasks *after* the Part VI compression tasks, and take the removed material as input.

Every appendix must be **at least 80% tabular or diagrammatic**. If it reads like prose, it is not a quick reference.

## What to fix

1. **Build this from Chapter 57 and Chapter 58**, which are being compressed under `tasks/part-06/`. This appendix is the artefact Chapter 57 should have been.
2. A single-page decision tree with the nine subject branches (A to I) from Chapter 57 Step 1, rendered as a fold-out.
3. The audience / decision / evidence / leave-out table from Chapter 57, verbatim.
4. The abstraction ladder table, verbatim.
5. The ten-row selection matrix, verbatim.
6. The eight-context minimum-set table from Chapter 58's summary, including the exclusions, which are the point.
7. Chapter 62's per-domain review checklists, compressed, since those are being cut from that chapter.
8. **Two pages maximum.** If it does not fit on two pages it is not a one-page selector.

## Definition of done

- [ ] Fits on two printed pages.
- [ ] At least 80% tabular or diagrammatic.
- [ ] Every element traceable to Chapter 57, 58 or 62.
- [ ] Exclusions from Chapter 58 are preserved.

## Do not

- Do not write new prose. Assemble from Part II and Part VI.
- Do not reproduce diagrams from the OMG, Open Group or BIAN specifications. Draw originals.
- Do not leave a single `Build this quick-reference section...` line in the file.
