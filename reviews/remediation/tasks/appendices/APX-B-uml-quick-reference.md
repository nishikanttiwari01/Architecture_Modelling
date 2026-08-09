---
task_id: "APX-B-uml-quick-reference"
file: "manuscript/appendices/appendix-b-uml-quick-reference.md"
part: "Appendices"
phase: 3
current_words: 0
target_words: 2200
grade: "F"
passes: "write from source material"
claimed_by: ""
claimed_at: ""
status: "open"
---

# APX-B-uml-quick-reference: Appendix B: UML Quick Reference

**File:** `manuscript/appendices/appendix-b-uml-quick-reference.md`
**Now:** 0 words, grade F. **Target:** 2200 words.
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

1. Per diagram type (use case, class, component, sequence, activity, state machine, deployment): the five to eight symbols that carry 90% of the meaning, **drawn**.
2. Multiplicity notation: `1`, `0..1`, `*`, `1..*`.
3. **The association / aggregation / composition / generalisation / dependency arrowhead key.** Beginners get this wrong more than anything else in UML.
4. Sequence-diagram synchronous versus asynchronous versus reply line styles. Chapter 60 already states this: *"UML sequence diagrams distinguish synchronous, asynchronous and reply messages by line and arrowhead style."*
5. The `alt` / `opt` / `loop` / `par` fragment keywords.
6. A when-to-use-which selection table.
7. The version statement: UML 2.5.1, December 2017.
8. Source: Chapter 4 and the `FIG-04-00` notation plate from `GLOBAL-05`.

## Definition of done

- [ ] Every symbol named in Chapter 4 is drawn here.
- [ ] The five relationship arrowheads appear together in one key.
- [ ] Three pages maximum, at least 80% diagrammatic.

## Do not

- Do not write new prose. Assemble from Part II and Part VI.
- Do not reproduce diagrams from the OMG, Open Group or BIAN specifications. Draw originals.
- Do not leave a single `Build this quick-reference section...` line in the file.
