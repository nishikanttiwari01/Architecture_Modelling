---
task_id: "APX-F-data-modelling-quick-reference"
file: "manuscript/appendices/appendix-f-data-modelling-quick-reference.md"
part: "Appendices"
phase: 3
current_words: 0
target_words: 2400
grade: "F"
passes: "write from source material"
claimed_by: ""
claimed_at: ""
status: "open"
---

# APX-F-data-modelling-quick-reference: Appendix F: Data Modelling Quick Reference

**File:** `manuscript/appendices/appendix-f-data-modelling-quick-reference.md`
**Now:** 0 words, grade F. **Target:** 2400 words.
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

1. Conceptual / logical / physical in one comparison table, with what each does and does not contain.
2. **Crow's-foot cardinality and optionality, drawn**, with the IE and Barker variants noted.
3. **Normal forms 1NF to 3NF, one line each**, plus BCNF named and denormalisation with its trade-off. Note that 'normal form' currently appears zero times in the whole manuscript.
4. Many-to-many resolution in one diagram.
5. Supertype and subtype notation.
6. Key types: natural, surrogate, composite, foreign.
7. The ERD versus DFD versus lineage selection rule, already stated in Chapter 19: *"Use an ERD for structure, a DFD for movement and a sequence or dynamic view for ordered runtime interaction."*
8. The PROV-DM entity / activity / agent triple from Chapter 58.
9. **An authority vocabulary**: owner, steward, system of record, authoritative source, technical custodian. Three chapters distinguish these and no single page defines them together.
10. Star schema and grain, in one box.
11. Source: Chapter 8 (after its expansion), Chapter 19, and the `FIG-08-00` plate.

## Definition of done

- [ ] Crow's foot is drawn with optionality.
- [ ] 1NF to 3NF are stated.
- [ ] The authority vocabulary appears in one table.
- [ ] Three pages maximum.

## Do not

- Do not write new prose. Assemble from Part II and Part VI.
- Do not reproduce diagrams from the OMG, Open Group or BIAN specifications. Draw originals.
- Do not leave a single `Build this quick-reference section...` line in the file.
