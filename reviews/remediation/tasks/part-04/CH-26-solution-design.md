---
task_id: "CH-26-solution-design"
file: "manuscript/part-04-architecture-lifecycle/26-solution-design.md"
part: "IV"
phase: 2
current_words: 2909
target_words: 3600
grade: "C+"
passes: "Pass A, Pass B, Pass C, Rule 7, Rule 11"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-26-solution-design: Solution Design

**File:** `manuscript/part-04-architecture-lifecycle/26-solution-design.md`
**Now:** 2909 words, grade C+. **Target:** 3600 words.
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

The options and trade-off reasoning is the high point of Part IV. Keep it.

**ADRs get two sentences** and no ADR is ever shown: *"A useful local form includes status, context, options, decision, consequences and links."* `ADR-26-01` is referenced by identifier in four chapters and **never reproduced**. In a beginner handbook about modelling, the single most-used architecture artefact in the industry gets no template, no example and no anti-pattern.

There is no ATAM or ADD-style method for deriving structure from drivers. *"Start with drivers, not a favourite solution"* is exhortation, not method.

## What to fix

1. **Reproduce `ADR-26-01` in full**, as a real worked artefact with all fields populated, plus a second deliberately weak ADR for the reader to critique. Add the Nygard and MADR formats by name and a rule for choosing.
2. **Add an ADR anti-pattern section**: decisions recorded after the fact, decisions with no rejected options, decisions with no consequences, ADRs used as design documents.
3. **Add Attribute-Driven Design** as a named method for deriving structure from drivers, and **ATAM** for evaluating the result. Cross-reference Chapter 28 for the review event; own the *method* here.
4. **Add risk-storming** as a lightweight alternative for teams that will not run an ATAM.
5. **Carry the spine.** `ADR-26-01` is created here from `QA-25-01` and `CON-25-01`.
6. Delete the 'starting point, not a mandatory method or document pack' disclaimer.
7. The microservice warning appears here twice and again in Chapters 27 and 28. **Chapter 5 keeps the only instance** (Rule 7). Delete all four here and in 27 and 28.
8. Rule 12: first-person passage. Hook: a decision that was right and was recorded so badly it got relitigated.

## Definition of done

- [ ] A complete worked ADR appears in the text.
- [ ] A second, weak ADR exists for critique.
- [ ] ADD and ATAM are named and taught as methods.
- [ ] Risk-storming is present.
- [ ] Zero microservice-warning repetitions.

## Do not

- Do not re-index Parts II and III by stage. Cross-reference and move on.
- Do not add another 'this is a menu, not a compulsory document pack' disclaimer. Chapter 24 keeps the only one (Rule 7).
