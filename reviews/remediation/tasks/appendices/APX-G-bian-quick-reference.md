---
task_id: "APX-G-bian-quick-reference"
file: "manuscript/appendices/appendix-g-bian-quick-reference.md"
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

# APX-G-bian-quick-reference: Appendix G: BIAN Quick Reference

**File:** `manuscript/appendices/appendix-g-bian-quick-reference.md`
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

1. **Resolve the identity conflict first.** `table-of-contents.md` and `BOOK_PLAN.md` both list this as *'Appendix G: Integrated End-to-End Scenarios and Practitioner Reference'*, which is Chapter 56's title. The file is titled *'Appendix G: BIAN Quick Reference'*. Decide, record in `DECISIONS.md`, and fix the losing side. **Recommended: keep it as the BIAN quick reference**, consistent with A to F being notation lookups, and correct the TOC. See `FM-03`.
2. The hierarchy: Business Area to Business Domain to Service Domain.
3. Service Domain anatomy, with Control Record and Behaviour Qualifier defined.
4. **Functional Patterns**, named and listed, which the manuscript currently mentions zero times.
5. The action terms: Initiate, Create, Update, Retrieve, Execute, Request, Control, Exchange, Capture, Notify.
6. The Semantic API resource and behaviour-qualifier URI shape.
7. Business Scenarios: what they are and how one is read.
8. The BIAN business object model, in outline.
9. The Service Landscape version statement.
10. **The cross-notation mapping cautions**, which are the most important content here: a Service Domain is not a microservice, not an application, not a team, not a BPMN lane, not a capability.
11. **A table of the Service Domains actually used in Part V**, with their Horizon Bank mappings. This appendix is only writable once `CH-49` has delivered real mappings.

## Definition of done

- [ ] The Appendix G identity conflict is resolved and recorded.
- [ ] Functional Patterns and action terms are listed.
- [ ] The cross-notation cautions are present.
- [ ] The Service Domains used in Part V are tabulated with their mappings.
- [ ] Three pages maximum.

## Do not

- Do not write new prose. Assemble from Part II and Part VI.
- Do not reproduce diagrams from the OMG, Open Group or BIAN specifications. Draw originals.
- Do not leave a single `Build this quick-reference section...` line in the file.
