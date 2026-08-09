---
task_id: "CH-55-measures-quality-gates"
file: "manuscript/part-05-bian-case-study/55-measures-quality-gates.md"
part: "V"
phase: 2
current_words: 2673
target_words: 3200
grade: "B-"
passes: "Pass A, Pass B, Pass C, Rule 2, Rule 6, Rule 7"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-55-measures-quality-gates: Measures, Quality Gates and the Full-Bank Coverage Audit

**File:** `manuscript/part-05-bian-case-study/55-measures-quality-gates.md`
**Now:** 2673 words, grade B-. **Target:** 3200 words.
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

**Genuinely honest and verifiably accurate.** The chapter audits its own repository and reports the result truthfully; the review verified every factual claim it makes (20 scenario records, 26 coverage rows, three with `scenario=Pending`). All true.

The methodological content is real and non-obvious:

> Do not use the existing matrix rows as their own denominator. That would report perfect coverage whenever missing rows are absent from both numerator and denominator.

The seven quality gates have named pass and fail conditions. The severity scheme is workable. And it refuses to launder its own weakness.

**What is missing: not one threshold, target or baseline anywhere.** *"The repository does not currently hold an approved target percentage, so the chapter does not invent one."* A measures chapter with zero targets is a measurement framework, not a measurement system. A reader cannot tell whether 19% Pending is good, bad or catastrophic, and the book will not say.

## What to fix

1. **Set illustrative targets for every measure** and label them. Then show how the target was derived and what happens when it is missed. This is the entire remaining gap in an otherwise strong chapter.
2. **Add a baseline and a trend.** One number at one point in time is not a measure.
3. **State what 19% Pending means.** Good, bad or catastrophic, and against what.
4. **Connect the coverage audit to the completed BIAN mappings** from Chapter 49, so the `HB-BIAN` coverage figures become real rather than `Pending / Unverified`.
5. Rule 12: first-person passage. Hook: a metric that was gamed.

## Definition of done

- [ ] The chapter carries Horizon Bank friction: at least one number with a unit, deadline, constraint that hurts, decision that went the other way, or thing that broke, labelled `Illustrative` where chosen, with its consequence shown.
- [ ] Every measure has an illustrative target with a stated derivation.
- [ ] A baseline and a trend direction exist.
- [ ] BIAN coverage figures reflect the completed Chapter 49 mappings.

## Do not

- Do not touch the denominator discipline argument or the self-audit. They are the chapter's contribution and the most intellectually honest passage in Part V.
- Do not invent BIAN Service Domain names. Use the published Service Landscape. If you cannot access it, stop and log in `BLOCKED.md`.
- Do not replace a deleted 'pending' with a different hedge (Rule 6).
- Do not narrate defects in the Horizon Bank catalogue. Fix the catalogue file.
