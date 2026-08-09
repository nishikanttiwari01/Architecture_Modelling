---
task_id: "APX-C-bpmn-quick-reference"
file: "manuscript/appendices/appendix-c-bpmn-quick-reference.md"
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

# APX-C-bpmn-quick-reference: Appendix C: BPMN Quick Reference

**File:** `manuscript/appendices/appendix-c-bpmn-quick-reference.md`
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

1. **The event matrix as a grid**: start / intermediate / end across, and message, timer, error, signal, escalation, compensation, conditional, link, terminate down. This is the single hardest thing for beginners and no prose substitutes for it.
2. Catch versus throw fill convention, and interrupting versus non-interrupting boundary style.
3. Event line weights: start thin, intermediate double, end thick.
4. Task types with their markers: user, service, script, manual, business rule, send, receive.
5. Gateway semantics with markers: exclusive X, parallel +, inclusive O, event-based pentagon, complex asterisk, with the token rule for each.
6. **The pool and lane rule**, already stated in Chapter 60: *"a sequence flow shows order inside one pool and does not cross a pool boundary, while a message flow connects two separate pools and must not join objects inside the same pool."*
7. Sequence versus message flow line styles.
8. Boundary-event exception patterns.
9. The implicit-split trap, in one line.
10. Version: BPMN 2.0.2.
11. Source: Chapter 6 and the `FIG-06-00` notation plate.

## Definition of done

- [ ] The event matrix exists as a grid.
- [ ] All five gateway markers are drawn.
- [ ] All seven task-type markers are drawn.
- [ ] Three pages maximum.

## Do not

- Do not write new prose. Assemble from Part II and Part VI.
- Do not reproduce diagrams from the OMG, Open Group or BIAN specifications. Draw originals.
- Do not leave a single `Build this quick-reference section...` line in the file.
