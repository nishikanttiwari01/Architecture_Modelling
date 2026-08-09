---
task_id: "CH-29-operations-support"
file: "manuscript/part-04-architecture-lifecycle/29-operations-support.md"
part: "IV"
phase: 2
current_words: 2637
target_words: 3400
grade: "C-"
passes: "Pass A, Pass B, Pass C, Rule 7, Rule 11"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-29-operations-support: Operations and Support

**File:** `manuscript/part-04-architecture-lifecycle/29-operations-support.md`
**Now:** 2637 words, grade C-. **Target:** 3400 words.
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

**Cites Google's SRE SLO chapter and omits the error budget**, which is the mechanism that chapter exists to introduce. Without it the SLO section has no decision consequence: it defines an SLO, notes *"It is an objective, not a guarantee"*, and stops.

Absent: burn-rate alerting, multi-window multi-burn-rate, error-budget policy, freezing feature work when the budget is exhausted, blameless postmortem structure, SLA versus SLO, on-call and toil, and any actual incident timeline. The chapter says *"An incident sequence or timeline should show detection, triage, ownership..."* and shows none.

The chapter also ends with this reader-facing production item: *"- [ ] `FIG-29-01` remains no further than Review pending author approval."*

## What to fix

1. **Add error budgets** and the policy that makes them operational. This is the chapter's missing centre.
2. **Add burn-rate alerting** and the symptom-versus-cause alerting decision.
3. **Add SLI, SLO and SLA** as three distinct things with the contractual difference stated.
4. **Add the blameless postmortem**: structure, timeline, contributing factors, action items with owners, and why blamelessness is a design choice about information flow rather than a courtesy.
5. **Show an incident timeline**, since the chapter asks for one. Use a Horizon Bank payment incident with real times.
6. **Add the feedback loop into architecture**: how an incident becomes an ADR, how operational evidence changes a target state. Nothing in the book currently closes this loop.
7. **Add** toil, on-call design, and DORA metrics named.
8. Delete the FIG-29-01 checklist item and the 'menu, not a compulsory pack' disclaimer.
9. Rule 12: first-person passage. Hook: an incident whose root cause was an architecture decision made two years earlier.

## Definition of done

- [ ] Error budgets, burn-rate alerting and error-budget policy are all present.
- [ ] A worked incident timeline with real times exists.
- [ ] Blameless postmortem structure is taught.
- [ ] The incident-to-architecture feedback loop is explicit.
- [ ] Zero production items in the review checklist.

## Do not

- Do not re-index Parts II and III by stage. Cross-reference and move on.
- Do not add another 'this is a menu, not a compulsory document pack' disclaimer. Chapter 24 keeps the only one (Rule 7).
