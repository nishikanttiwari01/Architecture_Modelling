---
task_id: "CH-25-requirements-analysis"
file: "manuscript/part-04-architecture-lifecycle/25-requirements-analysis.md"
part: "IV"
phase: 2
current_words: 2555
target_words: 4000
grade: "C"
passes: "Pass A, Pass B, Pass C, Rule 7, Rule 11"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-25-requirements-analysis: Requirements and Analysis

**File:** `manuscript/part-04-architecture-lifecycle/25-requirements-analysis.md`
**Now:** 2555 words, grade C. **Target:** 4000 words.
**Run:** Pass A, Pass B, Pass C, Rule 7, Rule 11
**Part's exclusive job:** Named methods that exist nowhere else in the book, tied to the NEED -> FR -> QA -> CON -> ADR -> VT spine.

## Verdict from the review

**Part IV's problem is that it re-indexes Parts II and III by lifecycle stage instead of adding method.** It is the shortest part in the book (18,310 words, 2,616 per chapter against 5,789 in Part II) and `how-to-use-this-book.md` recommends it to nobody.

The fix is not compression. It is **named methods that exist nowhere else in the book.** These are all currently absent from the entire 252,633-word manuscript:

| Concept | Occurrences book-wide |
|---|---|
| fitness function | **0** |
| evolutionary architecture | **0** |
| error budget | **0** |
| ISO/IEC 25010 | **0** |
| risk-storming | **0** |
| blameless postmortem | **0** |
| Conway's Law | **0** |
| utility tree / quality attribute workshop | **0** |
| Attribute-Driven Design | **0** |
| expand-contract | **0** |
| ATAM | 3, none in Part IV |
| TOGAF ADM | 7 files, **none in Part IV** |

**The spine.** Part IV's best idea is the ID-threaded worked example carried across five chapters: `NEED-25-01 -> FR-25-01 -> QA-25-01 -> CON-25-01 -> ADR-26-01 -> VT-25-01`. It is currently a paragraph per chapter. **Make it the spine of the whole part.** Every chapter picks the thread up where the last one left it and hands it on.

---

Cites the SEI six-part quality attribute scenario and gets its structure right (source, stimulus, environment, affected artefact, response, response measure) and then **never tells the reader how to generate one.**

No utility tree. No quality attribute workshop. No prioritisation of scenarios by business importance against architectural difficulty. No worked elicitation session.

It cites the 2013 SEI *webinar slide deck* rather than Bass, Clements and Kazman, *Software Architecture in Practice*, 4th edition (2021), which is where this material lives. The reference is given with two different URLs across Chapters 25/26 and 28.

**ISO/IEC 25010 is absent from the whole manuscript**, so *"Availability, performance, security, accessibility, usability, modifiability, recoverability and observability are examples"* is an unsourced ad-hoc list. MoSCoW is the only prioritisation technique named.

## What to fix

1. **Add the utility tree**, worked, with the standard (importance, difficulty) ranking on leaf scenarios.
2. **Add the quality attribute workshop** as a named, runnable method: participants, inputs, timeboxes, outputs.
3. **Add ISO/IEC 25010** as the quality model and replace the ad-hoc list.
4. **Replace the SEI citation** with *Software Architecture in Practice*, 4th ed., 2021, and use one URL.
5. **Add fitness functions**, which the book describes twice without naming (Chapters 26 and 27: *"Packages need a dependency rule... Tests or build rules can then check that constraint"*). Naming them gives the reader the literature; not naming them denies it. Cross-reference forward to Chapter 27.
6. **Carry the spine.** `NEED-25-01` arrives, `FR-25-01`, `QA-25-01`, `CON-25-01` and `VT-25-01` are derived here, visibly.
7. Add at least one prioritisation technique beyond MoSCoW, with a rule for choosing between them.
8. Delete the 'starting set, not a compulsory document pack' disclaimer.
9. Rule 12: first-person passage. Hook: an NFR that was written down and never tested.

## Definition of done

- [ ] Utility tree and quality attribute workshop are both taught as runnable methods.
- [ ] ISO/IEC 25010 is used.
- [ ] Fitness functions are named and defined.
- [ ] The SEI citation is replaced and consistent.
- [ ] The traceability spine visibly branches here.
- [ ] Word count at least 3,800.

## Do not

- Do not re-index Parts II and III by stage. Cross-reference and move on.
- Do not add another 'this is a menu, not a compulsory document pack' disclaimer. Chapter 24 keeps the only one (Rule 7).
