---
task_id: "CH-41-payments"
file: "manuscript/part-05-bian-case-study/41-payments.md"
part: "V"
phase: 2
current_words: 3555
target_words: 5000
grade: "C"
passes: "Pass A, Pass B, Pass C, Rule 2, Rule 6, Rule 7"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-41-payments: Payments, Clearing, Settlement, Correspondent Banking and Foreign Exchange

**File:** `manuscript/part-05-bian-case-study/41-payments.md`
**Now:** 3555 words, grade C. **Target:** 5000 words.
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

**This is the flagship chapter, the one the reader bought the book for, and it names no scheme, no message and no rule.**

What is right: the initiation / clearing / settlement separation is correct and well made (*"A single `Success` flag cannot represent these states safely"*); payer/payee versus debtor/creditor is a real distinction; nostro versus vostro, serial versus cover payment, and *"a message does not itself prove account funding, settlement or legal finality"* are all accurate.

What is absent:

| Term | Occurrences in the whole manuscript |
|---|---|
| SEPA, Faster Payments, TARGET2, CHAPS, Fedwire, RTP, FedNow | **0 each** |
| pacs.008, pacs.002, pacs.004, camt.053, camt.056, pain.001 | **0 each** |
| MT103, MT202COV, gpi, UETR | **0 each** |
| OUR / SHA / BEN | **0** |
| CBPR+ | 1, in a sentence declining to use it |

Sanctions screening, the single largest operational cost in cross-border payments, is **one control ID and nine words**. Payment fraud is one subordinate clause. Returns, recalls, R-messages and investigations are named with no rules and no time limits. PvP is correctly qualified and then abandoned; CLS is never named.

The chapter's own closing admission is disqualifying:

> The example is intentionally incomplete. Corridor rules, fee bearer, available currencies, cut-offs, legal finality, PvP coverage and correspondent agreements are pending. **Those gaps are part of the model, not editorial omissions.**

They are editorial omissions. A cross-border payments chapter that will not state whether charges are OUR, SHA or BEN has not described a cross-border payment.

## What to fix

1. **Choose a corridor and work it.** Label it illustrative. Suggested: a EUR cross-border payment over CBPR+ `pacs.008` with a serial correspondent, plus a domestic instant payment for contrast. Show the UETR-based status model and the MT-to-MX truncation risk.
2. **Name the schemes.** An RTGS with a cut-off, an instant scheme with a per-transaction SLA and no cut-off, a bulk scheme with a settlement cycle. Show how each changes the architecture. Use real characteristics even if the operator is illustrative.
3. **State the charge bearer.** OUR, SHA, BEN, and what each does to the accounting and the customer's expectation.
4. **Build sanctions screening properly:** list sources, field scope (name, address, BIC, country, goods), real-time versus batch, fuzzy-match threshold and its false-positive economics, L1/L2 escalation, four-eyes release, and the hit rate. This is one control ID today and it should be a section.
5. **Add payment fraud** as a distinct concern from sanctions, with its own latency budget.
6. **Add returns, recalls and investigations** with the time limits and the liability model.
7. **Map to real Service Domains:** `Payment Order`, `Payment Execution`, `Payment Initiation`, `Correspondent Bank Operations`, `Financial Instrument Clearing`, `Nostro Position Management`, `Financial Crime Detection`.
8. Delete the 'gaps are part of the model' paragraph.
9. Restore the `Chapter summary` and `Completion checklist` consistency: this chapter drops sections that 31 to 40 carry, and its review checklist is a mixed `[x]`/`[ ]` production tracker including *'`[ ]` Exact BIAN 14.0 payment objects remain to be verified in the mapping register'*, a to-do item printed in the book.
10. **Target 5,000 words.** This chapter is under-length for its importance.
11. Rule 12: first-person passage. Hook: a payment that was accepted, screened, and then could not be recalled.

## Definition of done

- [ ] The chapter carries Horizon Bank friction: at least one number with a unit, deadline, constraint that hurts, decision that went the other way, or thing that broke, labelled `Illustrative` where chosen, with its consequence shown.
- [ ] A worked corridor with a named message standard and a status model.
- [ ] Charge bearer, cut-offs and finality are all stated.
- [ ] Sanctions screening is a full section with thresholds and escalation.
- [ ] Real Service Domains named.
- [ ] Zero production to-do items in the review checklist.
- [ ] At least 4,800 words.

## Do not

- Do not invent BIAN Service Domain names. Use the published Service Landscape. If you cannot access it, stop and log in `BLOCKED.md`.
- Do not replace a deleted 'pending' with a different hedge (Rule 6).
- Do not narrate defects in the Horizon Bank catalogue. Fix the catalogue file.
