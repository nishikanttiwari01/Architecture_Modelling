# FIG-38-01: Deposit and account lifecycle

## Purpose

Show the controlled lifecycle of a transaction account and the additional maturity branch for a term deposit.

## Audience

Business analysts, deposit operations, product owners, finance stakeholders and architects.

## Question answered

How are accounts opened, funded, serviced, charged, accrued and closed?

## Notation

Camunda-compatible BPMN 2.0 collaboration. Editable source: `diagrams/source/bpmn/FIG-38-01-deposit-account-lifecycle.bpmn`. Publication export: `diagrams/exported/svg/FIG-38-01-deposit-account-lifecycle.svg`.

## Required elements

- Scenarios `HB-SCN-04 Open and Fund a Transaction Account` and `HB-SCN-05 Place, Accrue and Mature a Term Deposit`; value stream `HB-VS-03 Acquire and Service Deposit or Account`; process `HB-PROC-02 Originate and Service Deposits`.
- `Customer` pool and `Horizon Bank` pool with lanes `Channel and fulfilment`, `Product and pricing`, `Deposit account servicing`, `Interest, fees and correspondence`, and `Finance and reconciliation`.
- Catching message start event `Eligible customer requests deposit product`; none end events `Active account`, `Matured or rolled over`, `Closed and retained`, and `Refused, withdrawn or failed`.
- Tasks: retrieve the product and price authorised by the accountable product and pricing roles; confirm customer, mandate and due-diligence status; evaluate eligibility; present terms; create agreement and account; send funding instructions; activate; collapsed subprocesses `Recurring deposit servicing` and `Term-deposit servicing`; calculate interest and fees; generate statement or notice; process maturity instruction; resolve closure conditions; close and retain.
- Exclusive gateways: `Product path?` with `transaction account` and `term deposit`; `Eligibility outcome?` with `eligible`, `refer`, and `refuse`; `Funding required before activation?` with `yes` and `no`; `Accrual calculation successful?` with `yes` and `exception`; `Maturity instruction?` with `roll over`, `repay`, and `refer`; and `Closure conditions resolved?` with `yes` and `no`. Each is data-based and every outgoing sequence flow is labelled.
- Event-based gateway `Await terms response` follows `Present terms` and leads only to catching intermediate message events `Terms accepted` and `Customer withdraws`, or catching intermediate timer event `Terms-response period expired`. Event-based gateway `Await required funding` follows `Send funding instructions` and leads only to catching intermediate message events `Funding confirmed` and `Customer withdraws`, or catching intermediate timer event `Funding period expired`. Timer durations are governed outside the figure.
- Catching intermediate timer event `Governed maturity date reached` follows `Term-deposit servicing`. Interrupting message boundary event `Early-break request received` is attached to `Term-deposit servicing` and routes to the governed early-break referral before any closure or repayment.
- Applications `HB-APP-013 Enterprise Product Catalogue`, `HB-APP-014 Pricing and Fee Management`, `HB-APP-020 Deposit Account Processing`, `HB-APP-021 Interest and Fee Accrual`, `HB-APP-022 Statement and Correspondence Management`, `HB-APP-058 Product Subledger Platform`, `HB-APP-060 Enterprise Reconciliation`.
- Controls `HB-CTRL-07 Product and Price Approval`, `HB-CTRL-08 Deposit Posting and Available-Funds Control`, `HB-CTRL-09 Deposit Interest and Fee Calculation`, `HB-CTRL-43 Customer Statement and Communication Completeness`.

## Required relationships

Show eligibility before agreement creation, funding before activation where required, and normal servicing as a collapsed reusable subprocess. `HB-INT-019 Deposit Price Retrieval` informs account processing. `HB-INT-028 Deposit Accrual Event` publishes from `HB-APP-021` to `HB-APP-076 Enterprise Event Streaming Platform`; do not draw it directly to every later consumer. Finance compares populations using `HB-REC-003`, `HB-REC-004`, `HB-REC-005` and `HB-REC-006` without silently changing source records.

## Main flow or structure

The top path covers a transaction account from request to activation and recurring servicing. A clearly labelled term-deposit branch adds placement, accrual, maturity instruction, rollover or repayment. A final closure subprocess rejoins the paths only after outstanding postings, interest, fees, holds and communications are resolved.

## Alternative and exception flows

Show eligibility referral or refusal, duplicate account request, incomplete fulfilment, funding expiry or failure through the specified catching events, failed accrual run and restart, calculation exception, returned communication, the attached early-break message boundary path, unresolved closure item, and customer withdrawal. Do not specify cooling-off, tax, rate, timer-duration or dormancy rules.

## Scope

Scope is the logical business process for `HB-PRD-02 Transaction Account` and `HB-PRD-03 Term Deposit`.

## Exclusions

Exclude credit or overdraft lifecycle, payment-clearing detail, detailed accounting journals, country rules, numerical rates and service targets, physical application topology and exact BIAN mappings.

## Accessibility requirements

Use standard BPMN symbols with textual lane and branch labels. Mark transaction-account and term-deposit paths with text as well as container styling. Use solid red labelled sequence flows or solid red labelled borders for failed or refused outcomes. Minimum text size after placement is 12 pt on the spread.

## Source references

[OMG-BPMN], [BIAN-SERVICE-LANDSCAPE-14], Horizon Bank product, scenario, application, interface, accounting, reconciliation and control catalogues.

## Chapter placement and caption

Place immediately after the ten-stage list under `## Account opening process` and before the paragraph beginning `A Business Process Model and Notation (BPMN) model should show`.

Publication caption: `Figure FIG-38-01. Deposit and account lifecycle. It separates opening, funding and recurring servicing from the additional placement, maturity and early-break decisions of a term deposit.`

## Publication target

Two-page spread, 9.0 by 7.0 inches.

## Review criteria

- Exactly two pools and five Horizon Bank lanes are shown.
- Transaction-account and term-deposit paths are separately labelled.
- Funding, activation, accrual, statement and closure are distinct activities.
- All six exclusive gateways, both event-based gateways, their six catching events and the attached early-break boundary event use the specified BPMN types; no unlisted decision gateway is introduced.
- At least six named exception paths are visible.
- No deposit element is labelled as a credit facility and no direct `HB-INT-028` consumer is invented.
- No clipping, overlap or text below 12 pt after placement occurs on the spread.
