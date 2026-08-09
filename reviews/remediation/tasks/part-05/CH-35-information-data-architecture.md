---
task_id: "CH-35-information-data-architecture"
file: "manuscript/part-05-bian-case-study/35-information-data-architecture.md"
part: "V"
phase: 2
current_words: 3874
target_words: 3800
grade: "B-"
passes: "Pass A, Pass B, Pass C, Rule 2, Rule 6, Rule 7"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-35-information-data-architecture: Enterprise Information and Data Architecture

**File:** `manuscript/part-05-bian-case-study/35-information-data-architecture.md`
**Now:** 3874 words, grade B-. **Target:** 3800 words.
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

**The best chapter in Chapters 31 to 43.** The qualified system-of-record treatment teaches something working architects get wrong:

> `HB-APP-033 Payment Initiation Service` is authoritative for instruction content before acceptance. `HB-APP-034 Payment Orchestration` becomes authoritative for governed execution status... No conflict exists if the boundaries are explicit. A conflict arises when two applications claim the same attribute, purpose, legal entity and effective time, or when neither is authorised to establish it.

Correct, non-obvious and precisely stated. `HB-SOR-22 Reconciliation Break Authority` is likewise a distinction three programmes get wrong.

Weaknesses: BCBS 239 is cited once and never applied; the eleven principles are not walked. The effective-time / recording-time / processing-time / reporting-cut-off distinction is stated and never demonstrated with a worked late adjustment. And the chapter contains **the only number with a unit in 48,000 words**, used to explain why numbers are meaningless.

## What to fix

1. **Walk BCBS 239.** At least the principles that bite on architecture: accuracy and integrity, completeness, timeliness, adaptability. Show what each demands of the model.
2. **Demonstrate the time distinction** with a worked late adjustment: a transaction booked on day T with a value date of T-2, discovered on T+3, and what each of the four time fields does.
3. **Give the data quality targets real numbers** and label them illustrative (Rule 6). The chapter's own argument that '99.9 per cent complete is meaningless without population, cut-off, exclusions, materiality and approval' is correct, so supply those five things and then state the target.
4. **Map the systems of record to BIAN Service Domains.** This is the natural home for `Party Reference Data Directory`, `Current Account`, `Payment Order` and `Customer Agreement`.
5. Rule 12: first-person passage. Hook: two systems that both claimed to be the golden source.

## Definition of done

- [ ] The chapter carries Horizon Bank friction: at least one number with a unit, deadline, constraint that hurts, decision that went the other way, or thing that broke, labelled `Illustrative` where chosen, with its consequence shown.
- [ ] BCBS 239 principles are applied, not just cited.
- [ ] A worked late-adjustment example exercises all four time fields.
- [ ] Data quality targets have numbers with the five qualifying dimensions supplied.
- [ ] Systems of record map to named Service Domains.

## Do not

- Do not touch the qualified system-of-record argument or `HB-SOR-22`. They are the chapter's contribution.
- Do not invent BIAN Service Domain names. Use the published Service Landscape. If you cannot access it, stop and log in `BLOCKED.md`.
- Do not replace a deleted 'pending' with a different hedge (Rule 6).
- Do not narrate defects in the Horizon Bank catalogue. Fix the catalogue file.
