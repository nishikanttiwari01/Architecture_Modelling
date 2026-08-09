---
task_id: "APX-E-c4-quick-reference"
file: "manuscript/appendices/appendix-e-c4-quick-reference.md"
part: "Appendices"
phase: 3
current_words: 0
target_words: 1600
grade: "F"
passes: "write from source material"
claimed_by: ""
claimed_at: ""
status: "open"
---

# APX-E-c4-quick-reference: Appendix E: C4 Quick Reference

**File:** `manuscript/appendices/appendix-e-c4-quick-reference.md`
**Now:** 0 words, grade F. **Target:** 1600 words.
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

1. The four levels with a one-sentence definition of each.
2. **The element anatomy**: name, type in square brackets, optional technology, short description. This is the convention Chapter 5 currently never states and it is the whole practical craft of C4.
3. The container definition verbatim from the official documentation, with the Docker clarification in a box.
4. **The mandatory key rule.** Brown's most-repeated instruction, absent from Chapter 5's review checklist.
5. Supplementary diagram types: dynamic, deployment, system landscape.
6. Required-output rules: title stating type and scope, key explaining notation, technology on containers and components, labelled relationships with protocol at process boundaries.
7. Relationship naming: verb phrase, present tense, from the source's perspective.
8. The 'you probably only need levels 1 and 2' guidance.
9. Common mistakes, from Chapter 5.
10. Source: Chapter 5 and the `FIG-05-00` anatomy plate.

## Definition of done

- [ ] Element anatomy and the key rule both appear.
- [ ] Two pages maximum.
- [ ] The container/Docker clarification is present.

## Do not

- Do not write new prose. Assemble from Part II and Part VI.
- Do not reproduce diagrams from the OMG, Open Group or BIAN specifications. Draw originals.
- Do not leave a single `Build this quick-reference section...` line in the file.
