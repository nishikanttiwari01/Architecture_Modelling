---
task_id: "CH-24-discovery"
file: "manuscript/part-04-architecture-lifecycle/24-discovery-problem-definition.md"
part: "IV"
phase: 2
current_words: 2595
target_words: 3200
grade: "C+"
passes: "Pass A, Pass B, Pass C, Rule 7, Rule 11"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-24-discovery: Discovery and Problem Definition

**File:** `manuscript/part-04-architecture-lifecycle/24-discovery-problem-definition.md`
**Now:** 2595 words, grade C+. **Target:** 3200 words.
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

The best-organised chapter in Part IV and the strongest problem-statement template in the book. Keep both.

Missing: any elicitation technique. No interview protocol, no observation guide, no how-to for EventStorming beyond one paragraph, and no data-gathering method for the "evidence register" the chapter repeatedly demands.

Six bolded-question openers in this chapter alone: *"It asks: **what problem or opportunity deserves attention...**"*, *"A problem statement answers: **what undesirable situation occurs...**"*, and four more.

## What to fix

1. **Add elicitation technique**, worked: a named interview protocol with question types; an observation guide; a document-analysis method; how to run the EventStorming big-picture format for discovery (cross-reference Chapter 10 for the notation, own the *discovery use* here).
2. **Add a method for building the evidence register** the chapter demands. What counts as evidence, how it is recorded, how a claim is retired when contradicted.
3. **Start the traceability spine.** `NEED-25-01` originates here. Show it being created from a specific piece of evidence.
4. **This chapter keeps the one surviving 'menu, not a compulsory document pack' disclaimer.** Chapters 25 to 29 lose theirs.
5. Six bolded-question openers. Rule 7.
6. Ten to twelve gerund-bullet common mistakes with no diagnosis. Chapter 60 does this properly with a heading and an explanation per mistake. Adopt that treatment or delete the list.
7. Rule 12: first-person passage. Hook: a discovery that found the stated problem was not the real one.

## Definition of done

- [ ] At least two named elicitation techniques, worked.
- [ ] A method for the evidence register.
- [ ] `NEED-25-01` originates here and is visibly derived.
- [ ] Common mistakes have diagnosis, not just labels.

## Do not

- Do not re-index Parts II and III by stage. Cross-reference and move on.
- Do not add another 'this is a menu, not a compulsory document pack' disclaimer. Chapter 24 keeps the only one (Rule 7).
