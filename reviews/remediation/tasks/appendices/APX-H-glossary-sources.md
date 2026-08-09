---
task_id: "APX-H-glossary-sources"
file: "manuscript/appendices/appendix-h-glossary-sources.md"
part: "Appendices"
phase: 3
current_words: 0
target_words: 4500
grade: "F"
passes: "write from source material"
claimed_by: ""
claimed_at: ""
status: "open"
---

# APX-H-glossary-sources: Appendix H: Glossary and Source Notes

**File:** `manuscript/appendices/appendix-h-glossary-sources.md`
**Now:** 0 words, grade F. **Target:** 4500 words.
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

1. **This is the highest-value appendix in the book**, because the source keys are currently a dangling reference system used in all 63 chapters and resolved nowhere.
2. **An A to Z glossary of roughly 150 entries**, every term the book italicises, bolds or boxes, each with the chapter of first definition. `GLOSSARY.md` exists at repository root at 47,776 words and is not in the manuscript; harvest from it.
3. **An abbreviations list**: ADR, ASVS, BIAN, BPMN, CDD, DMN, DRD, ECL, EDD, ERD, FEEL, IaC, KYC, LCR, NSFR, RPO, RTO, SLI, SLO, SoR, STRIDE, UCP, WCAG, XMI and the rest.
4. **A source-key index resolving every bracketed key to a full citation, version and access date.** Extract programmatically: `grep -rhoE '\[[A-Z][A-Z0-9-]+\]' manuscript/ | sort -u`. Every key must resolve. Any key with no citation is a defect; any citation with no key is dead weight (see `GLOBAL-04`).
5. **A version-notes page** listing every specification version the book depends on with its stated date, so a reader in 2028 can see immediately what has moved: UML 2.5.1, BPMN 2.0.2, DMN 1.5, ArchiMate 4, C4, ISO/IEC/IEEE 42010:2022, ISO/IEC/IEEE 29148:2018, ISO/IEC 25010, BIAN Service Landscape 14.0, OpenAPI 3.1.1, AsyncAPI 3.1.0, CloudEvents 1.0.2, SysML 2.0.
6. **Fix `STATUS.md`**, which misreports this appendix as 'In progress'. It is an untouched stub identical to the other seven.
7. Add a script at `scripts/check-source-keys.py` that fails the build if any in-text key does not resolve in this appendix.

## Definition of done

- [ ] Every bracketed source key used anywhere in the manuscript resolves here.
- [ ] `scripts/check-source-keys.py` exists and passes.
- [ ] At least 140 glossary entries, each with a chapter reference.
- [ ] The version-notes table covers every specification the book depends on.
- [ ] `STATUS.md` is corrected.

## Do not

- Do not write new prose. Assemble from Part II and Part VI.
- Do not reproduce diagrams from the OMG, Open Group or BIAN specifications. Draw originals.
- Do not leave a single `Build this quick-reference section...` line in the file.
