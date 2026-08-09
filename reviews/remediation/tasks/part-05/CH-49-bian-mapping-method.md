---
task_id: "CH-49-bian-mapping-method"
file: "manuscript/part-05-bian-case-study/49-bian-mapping-method.md"
part: "V"
phase: 2
current_words: 2775
target_words: 4500
grade: "D+"
passes: "Pass A, Pass B, Pass C, Rule 2, Rule 6, Rule 7"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-49-bian-mapping-method: BIAN Mapping Method and Full-Stack Traceability

**File:** `manuscript/part-05-bian-case-study/49-bian-mapping-method.md`
**Now:** 2775 words, grade D+. **Target:** 4500 words.
**Run:** Pass A, Pass B, Pass C, Rule 2, Rule 6, Rule 7
**Part's exclusive job:** One bank, worked, with real BIAN Service Domains named and mapped.

## This task now has an external target and a commercial reason

**BIAN launched a Practitioner certification roadmap in 2026** with four paths (Enterprise Architect, Solution Architect and Developer, Data Architect, Business Professional). Three facts change what this task is for. See `reviews/POSITIONING-RESEARCH-2026-08-09.md` section 3.2.

1. The official text is Van Haren's *BIAN 2nd Edition*, which teaches the framework conceptually.
2. **The exam is tested at Bloom Levels 1 and 2 only: Remembering and Understanding.** No Applying, Analysing or Evaluating anywhere in it.
3. Self-study is not permitted for the Practitioner course.

So there is a growing, certified, motivated audience, an official conceptual text, and **no published book showing BIAN applied end to end to a real bank with worked Service Domain mappings.** Bloom Level 3 and above is unoccupied. That is exactly what this chapter claims to be.

**This is no longer "fix a weak chapter". It is "occupy an empty category."**

### The syllabus is now the completion checklist

The published Practitioner syllabus names its key terms. The manuscript currently contains almost none of them. Every term below must be defined and used in Part V, with this chapter owning the method:

| Syllabus term | Occurrences in the manuscript today |
|---|---|
| Functional Pattern | **0** |
| Information Profile | **0** |
| Action Term | **0** |
| Generic Artifact | **0** |
| Business Object Model / BIAN BOM | **0** |
| Service Operation | **0** |
| Semantic API Endpoint | **0** |
| Service Connection | **0** |
| First Order Connection | **0** |
| Frame of Reference | **0** |
| Tailoring and Customising the BIAN Architecture | **0** |
| BIAN Metamodel | **0** |
| Behaviour Qualifier | 1, undefined |
| Wireframe | 1, undefined, in a bullet |
| Control Record | 4, definitional only |
| Business Area | 2, in a glossary list |

Also match the syllabus topic weighting, which Part V currently inverts: the architecture itself is 36% of the exam and applying the standard across layers and transversal views is 27%. Part V is heavy on domain narrative and empty on metamodel and application. **BIAN and TOGAF** is a syllabus topic and is absent from Part V entirely.

## Verdict from the review

**Decision on record: BIAN stays in the title and the mappings get completed.** That makes this the highest-effort part of the remediation and the one that decides whether the book keeps its subtitle.

## The category failure

Part V is 90,828 words, 36% of the book, and BIAN is in the subtitle.

| BIAN artefact | Occurrences in Part V |
|---|---|
| A named, real BIAN Service Domain | **0** |
| Behaviour Qualifier | 1, in a bullet, undefined |
| Control Record | 4, all in Ch 31, all definitional |
| Functional Pattern | **0** |
| BIAN action terms (Initiate, Update, Retrieve, Execute, Request) | **0** |
| A BIAN Business Scenario walked end to end | **0** |

`examples/horizon-bank/bian-mapping-register.md` is four rows, all `Confidence: Pending | Verification Status: Unverified`. That is the entire BIAN content of a 26-chapter BIAN case study.

Chapter 31 calls this *"honest incompleteness."* It is not. `SOURCE_REGISTER.md` records that BIAN Service Landscape 14.0 and the Semantic API Practitioner Guide v8.1 were both accessed and marked "Checked". The work was possible and was not done.

## What every Part V chapter must now do

1. **Name real Service Domains.** Open the BIAN Service Landscape and use the actual names: `Current Account`, `Payment Order`, `Payment Execution`, `Party Reference Data Directory`, `Customer Offer`, `Consumer Loan`, `Card Authorization`, `Card Billing`, `Correspondent Bank Operations`, `Corporate Treasury`, `Custody Administration`, `Fraud Evaluation`, `Trade Finance Services`, and the rest.
2. **Map them to the `HB-APP-` catalogue** with a stated confidence and a stated rationale, not `Pending / Unverified`.
3. **Apply Rule 6.** Horizon Bank is fictional. It cannot have a fabricated RTO because every number about it is chosen. Choose one, label it `Illustrative`, and show what follows from it.
4. **Delete the "no diagram source is created in this pass" statement** (`GLOBAL-03`). All 26 sources exist on disk.
5. **Strip the 20-slot template.** Chapters 45 to 52 are structurally identical: 20 headings in the same order. Roughly 35 to 40% of each domain chapter is scaffolding.
6. **Stop narrating catalogue defects.** Passages like *"Although `HB-APP-024` lists `HB-INT-030` among its related interfaces, the interface record says that the mortgage consumer split is pending"* appear at least six times across Chapters 39, 40, 42 and 43. Fix the catalogue; do not narrate it to the reader.

## Horizon Bank's friction is the product, not clean-up

Published reviews of the competing architecture titles converge on one complaint: no running, connected case study that is actually worked through. This manuscript has one. Horizon Bank, with 90 applications, 106 interfaces, controlled identifiers, a decision log, a coverage matrix and traceability from need to verification, is the thing no competitor offers. **That is the book's competitive position, not a defect to tidy up.** See `reviews/POSITIONING-RESEARCH-2026-08-09.md` sections 2 and 5.

The asset is unusable while the bank has no friction. There is one number with a unit in the 47,953 words of Chapters 31 to 43, and it is used to argue that numbers are meaningless. No headcount, cost, volume, revenue, incident, deadline, regulator conversation, failed programme, vendor, budget, date or person. Ninety applications, 106 interfaces, 20 critical operations, 38 reconciliations, 43 controls, and not one of them has ever failed.

**Give Horizon Bank friction.** Every chapter needs at least one of: a number with a unit, a deadline, a constraint that hurts, a decision that went the other way, or a thing that broke. Horizon Bank is fictional, so under Rule 6 you choose the number, label it `Illustrative`, and then show the reader what follows from the choice. That is the entire point of a case study.

**Do this first, not last.** A chapter that gains its Service Domain names and keeps its frictionlessness has not been fixed. Rank this above every other edit in the chapter except naming the Service Domains themselves.

---

## This chapter

**This is the book's central BIAN chapter and it delivers method without result.** It is also the shortest chapter in Part V, at 2,775 words, for the single most important job in the part.

Eight steps, four conclusion types, a ten-row trace table, two figures, and its own closing admission:

> Its gap says that exact BIAN 14.0 objects and the many-to-many rationale are pending. That is an honest starting point, not a completed mapping.

It is the only place in the book that mentions Behaviour Qualifiers and wireframes, both undefined, both in a bullet list. Concepts introduced in Chapter 31 are re-taught here at greater length with less content.

**Carries a `## Deferred work` section.** Delete it (`GLOBAL-03`, Pass A) and apply Rule 6 to everything it names.

## What to fix

1. **This chapter is the priority of the whole Part V remediation.** The eight-step method is sound. Run it, in the book, to completion, on at least five Service Domains across different Business Areas.
2. **Produce the completed mapping register.** Replace `HB-BIAN-01` to `HB-BIAN-04` with real Service Domain names, real `HB-APP-` mappings, stated confidence, stated rationale, and the many-to-many cases worked. Update `examples/horizon-bank/bian-mapping-register.md` to match.
3. **Work one complete Semantic API**: the resource, its Control Record, two or three Behaviour Qualifiers, the action terms, a request and response shape, and a note on where Horizon Bank's published API diverges from the BIAN pattern and why.
4. **Define Behaviour Qualifiers and wireframes properly**, in prose, before using them.
5. **Show at least one mapping that fails**, where a Horizon Bank application spans three Service Domains or none, and what you do about it. A mapping method that never produces an awkward result has not been tested.
6. **Grow the chapter to at least 4,200 words.** It is currently the shortest in the part and carries the heaviest job.
7. Delete `## Deferred work` and the false diagram claim.
8. Rule 12: first-person passage. Hook: the first mapping that did not fit.

## Definition of done

- [ ] The chapter carries Horizon Bank friction: at least one number with a unit, deadline, constraint that hurts, decision that went the other way, or thing that broke, labelled `Illustrative` where chosen, with its consequence shown.
- [ ] Every syllabus term in the table above is defined and used somewhere in Part V, with this chapter owning the method.
- [ ] BIAN and TOGAF has a section somewhere in Part V.
- [ ] At least five Service Domains fully mapped with named objects, confidence and rationale.
- [ ] `bian-mapping-register.md` contains zero `Pending / Unverified` rows.
- [ ] One complete worked Semantic API with Control Record, Behaviour Qualifiers and action terms.
- [ ] At least one failed or awkward mapping worked through.
- [ ] At least 4,200 words.

## Do not

- **Do not close this task with any mapping left `Pending`.** If the Service Landscape is unavailable, stop and log in `BLOCKED.md`. This is the task the subtitle depends on.
- Do not invent BIAN Service Domain names. Use the published Service Landscape. If you cannot access it, stop and log in `BLOCKED.md`.
- Do not replace a deleted 'pending' with a different hedge (Rule 6).
- Do not narrate defects in the Horizon Bank catalogue. Fix the catalogue file.
