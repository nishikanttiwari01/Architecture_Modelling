---
task_id: "APX-D-archimate-quick-reference"
file: "manuscript/appendices/appendix-d-archimate-quick-reference.md"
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

# APX-D-archimate-quick-reference: Appendix D: ArchiMate Quick Reference

**File:** `manuscript/appendices/appendix-d-archimate-quick-reference.md`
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

1. **Run this after Chapter 7 is rewritten against C260.** If Chapter 7 still contains the ArchiMate 3.2 structure, this appendix will inherit the error.
2. The seven ArchiMate 4 domains: Common, Business, Digital, Physical, Strategy, Motivation, Implementation and Migration.
3. Core element shapes by domain, with the active-structure / behaviour / passive-structure column split. That split is what makes the language learnable.
4. **The relationship table with allowed source and target pairs.** This is where every ArchiMate beginner fails.
5. The eleven relationship arrowheads, drawn.
6. Specialisation notation, since it replaces the old layered element set.
7. Derivation rules in one line: a chain of structural relationships may be replaced by the weakest relationship in the chain.
8. The six or seven viewpoints worth knowing.
9. **A 'what changed in 4 versus 3.2' box**, including the removed elements (Gap, Constraint, Contract, Representation, the three Interaction elements) and the behaviour-element consolidation.
10. **A tool-support note**: which version the common tools implement. Chapter 61 reports Archi at 3.2.
11. The BIAN-mapping cautions, as originally planned for this appendix.

## Definition of done

- [ ] Seven correctly named domains.
- [ ] The relationship validity matrix is present.
- [ ] The 3.2-to-4 change box is present and complete.
- [ ] The tool-support note is present.
- [ ] Three pages maximum.

## Do not

- Do not write new prose. Assemble from Part II and Part VI.
- Do not reproduce diagrams from the OMG, Open Group or BIAN specifications. Draw originals.
- Do not leave a single `Build this quick-reference section...` line in the file.
