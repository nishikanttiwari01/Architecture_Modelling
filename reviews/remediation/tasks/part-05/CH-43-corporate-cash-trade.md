---
task_id: "CH-43-corporate-cash-trade"
file: "manuscript/part-05-bian-case-study/43-corporate-cash-trade.md"
part: "V"
phase: 2
current_words: 3482
target_words: 4400
grade: "C"
passes: "Pass A, Pass B, Pass C, Rule 2, Rule 6, Rule 7"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-43-corporate-cash-trade: Corporate Banking, Cash Management and Trade Finance

**File:** `manuscript/part-05-bian-case-study/43-corporate-cash-trade.md`
**Now:** 3482 words, grade C. **Target:** 4400 words.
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

Two half-chapters welded together; neither gets the room it needs. The opening is the best sentence in Part V: *"Corporate banking is not retail banking with larger balances."* The mandate and approval-matrix treatment earns it: *"Authentication identifies the user; it does not prove that the user may release this instruction."*

The cash-management boundary is well drawn and is the chapter's real contribution: `HB-APP-047` calculates a sweep instruction; the payment and account applications authorise and post the movement.

**Virtual accounts are named, not modelled.** One clause. Absent: virtual IBAN issuance and BIC routing, on-behalf-of payment structures and their sanctions-screening consequence, the reconciliation model that makes virtual accounts commercially worth buying, interest allocation across a notional pool, cross-guarantee and right-of-set-off documentation, and the intercompany-loan accounting that physical sweeping creates.

**Trade finance.** UCP 600 is cited once and correctly hedged, and then no article, no five-banking-day examination period, no discrepancy taxonomy and no refusal-notice mechanics under Article 16 follow.

**Host-to-host**, the single most important corporate connectivity question, is disposed of as an explicit design gap.

## What to fix

1. **Model virtual accounts properly:** vIBAN issuance and routing, OBO structures and the sanctions consequence, the reconciliation model, notional pool interest allocation, and the intercompany-loan accounting that physical sweeping creates. This is what corporates buy.
2. **Do UCP 600 properly:** the five-banking-day examination period, the discrepancy taxonomy, Article 16 refusal-notice mechanics. Otherwise drop the citation.
3. **Build host-to-host:** file encryption and signing, control totals, partial acceptance, resubmission, technical-client identity. It is currently a named gap and it is the most common corporate integration in existence.
4. **Consider splitting into two chapters** under the no-deletion strategy this is permitted as an addition: 43a Corporate Banking and Cash Management, 43b Trade Finance. Each currently has half the room it needs. Record the decision in `DECISIONS.md`.
5. **Map to real Service Domains:** `Corporate Current Account`, `Cash Management`, `Trade Finance Services`, `Documentary Credit`, `Guarantee`, `Corporate Treasury`.
6. Keep the mandate and approval-matrix material and the cash-management boundary.
7. Rule 12: first-person passage. Hook: a sweep that moved money across a border nobody had checked.

## Definition of done

- [ ] The chapter carries Horizon Bank friction: at least one number with a unit, deadline, constraint that hurts, decision that went the other way, or thing that broke, labelled `Illustrative` where chosen, with its consequence shown.
- [ ] Virtual accounts are modelled, not named.
- [ ] UCP 600 mechanics are worked or the citation is dropped.
- [ ] Host-to-host is designed.
- [ ] Real Service Domains named.
- [ ] If split, both chapters are at least 3,000 words.

## Do not

- Do not invent BIAN Service Domain names. Use the published Service Landscape. If you cannot access it, stop and log in `BLOCKED.md`.
- Do not replace a deleted 'pending' with a different hedge (Rule 6).
- Do not narrate defects in the Horizon Bank catalogue. Fix the catalogue file.
