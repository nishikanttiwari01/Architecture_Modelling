---
task_id: "CH-28-architecture-review"
file: "manuscript/part-04-architecture-lifecycle/28-architecture-review.md"
part: "IV"
phase: 2
current_words: 2732
target_words: 3000
grade: "D+"
passes: "Pass A, Pass B, Pass C, Rule 7, Rule 11"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-28-architecture-review: Architecture Review

**File:** `manuscript/part-04-architecture-lifecycle/28-architecture-review.md`
**Now:** 2732 words, grade D+. **Target:** 3000 words.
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

**Comprehensively outclassed by Chapter 62 on its own subject.** A reader who reads Chapter 28 and then Chapter 62 will conclude Chapter 28 wasted their time.

Chapter 62 has: a four-level severity model S1 to S4; an explicit definition of *blocking* (*"it makes a stated critical outcome unachievable or unsafe; it removes evidence the organisation must legally or contractually produce"*); the ATAM citation and risk-theme synthesis (*"A review ending in forty undifferentiated comments has failed... Raise three or four themes such as 'payment status has no single authority' rather than the forty instances"*); attendee lists per review type; a worked example with governed identifiers; and the closing line *"Thirty styling comments would not have been a review."*

Chapter 28 has three outcome labels it immediately disclaims (*"These are not universal standard terms. Organisations may use different labels"*) and one sentence of severity guidance.

You chose not to merge. So the two chapters must be given **different jobs**, and Chapter 28 must acquire content Chapter 62 does not have.

## What to fix

1. **Split the job explicitly.** Chapter 62 owns the *checklists and severity machinery* as reference. Chapter 28 owns **running the review as an event**: who is in the room, how the session is facilitated, how disagreement is handled, how findings are synthesised into themes, how closure is evidenced, and what to do when the review is political rather than technical. Nothing in Chapter 62 covers any of that.
2. **Add ATAM properly**, as a runnable method with phases, participants and outputs. ATAM appears three times in the whole manuscript and none of them is in the lifecycle part.
3. **Add risk-storming** as the lightweight option, and a rule for choosing between ATAM, risk-storming and a walkthrough.
4. **Add the failure modes of review as a social event**: the review that becomes a style argument, the review with no decision rights, the review held after the code is written, the reviewer who is the only person who understands the system.
5. **Import Chapter 62's severity model by cross-reference**, not by restating it.
6. **Carry the spine.** The review evaluates `ADR-26-01` against `QA-25-01`.
7. Delete the 'menu, not a compulsory pack' disclaimer and the microservice-warning repetition.
8. Rule 12: first-person passage. This chapter needs it more than any other in Part IV. Hook: a review that changed a decision, or one that should have and did not.

## Definition of done

- [ ] Chapter 28 contains no material that Chapter 62 also contains, beyond cross-references.
- [ ] ATAM and risk-storming are taught as runnable methods.
- [ ] Facilitation, synthesis and closure are covered.
- [ ] A first-person passage exists.
- [ ] A one-line statement at the top of each chapter tells the reader which of the two to use when.

## Do not

- Do not re-index Parts II and III by stage. Cross-reference and move on.
- Do not add another 'this is a menu, not a compulsory document pack' disclaimer. Chapter 24 keeps the only one (Rule 7).
