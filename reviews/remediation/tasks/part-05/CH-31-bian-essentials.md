---
task_id: "CH-31-bian-essentials"
file: "manuscript/part-05-bian-case-study/31-bian-essentials.md"
part: "V"
phase: 2
current_words: 3482
target_words: 4200
grade: "C"
passes: "Pass A, Pass B, Pass C, Rule 2, Rule 6, Rule 7"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-31-bian-essentials: BIAN Essentials and the Case-Study Method

**File:** `manuscript/part-05-bian-case-study/31-bian-essentials.md`
**Now:** 3482 words, grade C. **Target:** 4200 words.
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

The concept table is the best thing in Part V at glossary level, and this is the single most useful sentence in the case study:

> more useful to read a Service Domain as a **logical responsibility boundary** than as a software prescription

But **Functional Patterns are never mentioned**, and that is where the real teaching value sits: a Control Record is the instance-level record of a Service Domain's functional pattern (Fulfil, Direct, Administer, Agree, Monitor, Track, Register, and the rest). Behaviour Qualifiers are listed in scope and never defined or used. Semantic APIs get one paragraph saying only that they do not remove implementation work.

**The fatal move is at line 181:**

> The candidate BIAN register deliberately contains only four unverified records: `HB-BIAN-01 Deposit Responsibility Candidate`, `HB-BIAN-02 Payment Responsibility Candidate`, `HB-BIAN-03 Credit Responsibility Candidate` and `HB-BIAN-04 Trade Finance Responsibility Candidate`. **This is honest incompleteness.**

Nine of eleven common-mistakes bullets are of the form *X is not Y*. The chapter's own summary defines BIAN four times by what it isn't.

## What to fix

1. **Delete 'This is honest incompleteness' and the paragraph around it.**
2. **Teach Functional Patterns.** Name them, explain that a Control Record is the instance record of one, and show one worked.
3. **Define and use Behaviour Qualifiers**, since the reader outcomes promise them.
4. **Replace the four `HB-BIAN-0N Responsibility Candidate` placeholders with real Service Domain names** and real mappings with stated confidence.
5. **Teach the BIAN action terms** (Initiate, Create, Update, Retrieve, Execute, Request, Control, Exchange, Capture, Notify) and the resource/behaviour-qualifier URI shape.
6. Rewrite the common-mistakes list so it defines by assertion first (Rule 7).
7. Rule 12: first-person passage. Hook: the first time a Service Domain boundary argument was won or lost.

## Definition of done

- [ ] The chapter carries Horizon Bank friction: at least one number with a unit, deadline, constraint that hurts, decision that went the other way, or thing that broke, labelled `Illustrative` where chosen, with its consequence shown.
- [ ] Functional Patterns, Control Records, Behaviour Qualifiers and action terms are all taught and worked.
- [ ] Zero `HB-BIAN-0N ... Candidate` placeholders; real Service Domain names throughout.
- [ ] 'Honest incompleteness' is gone.
- [ ] At most three `X is not Y` definitions in the common-mistakes list.

## Do not

- Do not invent BIAN Service Domain names. Use the published Service Landscape. If you cannot access it, stop and log in `BLOCKED.md`.
- Do not replace a deleted 'pending' with a different hedge (Rule 6).
- Do not narrate defects in the Horizon Bank catalogue. Fix the catalogue file.
