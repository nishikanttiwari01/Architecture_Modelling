---
task_id: "CH-34-application-integration-landscape"
file: "manuscript/part-05-bian-case-study/34-application-integration-landscape.md"
part: "V"
phase: 2
current_words: 4348
target_words: 3400
grade: "C"
passes: "Pass A, Pass B, Pass C, Rule 2, Rule 6, Rule 7"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-34-application-integration-landscape: Full Bank Application and Integration Landscape

**File:** `manuscript/part-05-bian-case-study/34-application-integration-landscape.md`
**Now:** 4348 words, grade C. **Target:** 3400 words.
**Run:** Pass A, Pass B, Pass C, Rule 2, Rule 6, Rule 7
**Part's exclusive job:** One bank, worked, with real BIAN Service Domains named and mapped.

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

Ninety logical applications, 106 interfaces and seventeen external-network classes listed by name. **Roughly 60% of the chapter is these three lists.**

The conceptual frame is sound. The role taxonomy (engagement, orchestration, processing, record authority, decision, insight, platform) is useful, and this is a real, teachable, frequently violated principle:

> For an API, the catalogue's producer provides the operation and the consumer invokes it... This rule makes arrows reviewable and prevents diagrams from reversing an interface merely because the business journey begins elsewhere.

**The external-network catalogue is where the fictional-bank problem becomes disabling:**

> Each record is `Unverified` because a real legal entity, contract, jurisdiction, membership and message profile have not been selected. **That is stronger governance than drawing a recognisable logo and implying a relationship exists.**

No. `HB-EXT-001 High-Value Payment Network` teaches nothing about the difference between an RTGS system with a 16:00 cut-off and an instant scheme with a 20-second SLA and no cut-off at all.

**Internal contradiction:** the completion checklist ticks "`[x]` Diagram production is explicitly deferred under the specification-first workflow" in a chapter that embeds three rendered SVG figures.

## What to fix

1. **Name the external networks.** Choose a jurisdiction, say it is illustrative, and use real scheme characteristics: an RTGS with a cut-off, an instant scheme with a per-transaction SLA, a card scheme, a correspondent network. Then show how each choice changes the architecture. This is the single highest-value change in the chapter.
2. **Move the 90-application, 106-interface and 17-network lists to `examples/horizon-bank/`** and keep only the rows the argument uses.
3. **Map the record-authority applications to BIAN Service Domains.**
4. Delete the contradictory completion checklist and the deferral claim (`GLOBAL-03`).
5. Keep the role taxonomy and the producer/consumer arrow rule.
6. Rule 12: first-person passage. Hook: an interface catalogue that disagreed with production.

## Definition of done

- [ ] The chapter carries Horizon Bank friction: at least one number with a unit, deadline, constraint that hurts, decision that went the other way, or thing that broke, labelled `Illustrative` where chosen, with its consequence shown.
- [ ] External networks have real characteristics (cut-offs, SLAs, finality) even if the operator is illustrative.
- [ ] Catalogue listings moved out; chapter at or below 3,400 words.
- [ ] Record-authority applications map to named Service Domains.
- [ ] Zero deferral claims.

## Do not

- Do not invent BIAN Service Domain names. Use the published Service Landscape. If you cannot access it, stop and log in `BLOCKED.md`.
- Do not replace a deleted 'pending' with a different hedge (Rule 6).
- Do not narrate defects in the Horizon Bank catalogue. Fix the catalogue file.
