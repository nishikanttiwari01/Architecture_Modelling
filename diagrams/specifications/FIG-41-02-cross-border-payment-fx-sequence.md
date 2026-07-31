# FIG-41-02: Cross-border payment and foreign-exchange sequence

## Purpose

Trace one cross-border payment with optional foreign exchange through authority, screening, routing, correspondent and settlement responsibilities.

## Audience

Payments, integration, settlement, treasury, financial-crime and operations stakeholders.

## Question answered

How does a payment proceed through screening, routing, correspondent and settlement responsibilities?

## Notation

PlantUML sequence diagram using the Part V shared style. Editable source: `diagrams/source/plantuml/FIG-41-02-cross-border-payment-fx-sequence.puml`. Publication export: `diagrams/exported/svg/FIG-41-02-cross-border-payment-fx-sequence.svg`.

## Required elements

- Scenario `HB-SCN-02 Execute Cross-Border Payment`.
- Participants: Authorised customer; `HB-APP-033 Payment Initiation Service`, `HB-APP-010 Customer Entitlement and Mandate Service`, `HB-APP-018 Name and Sanctions Screening`, `HB-APP-020 Deposit Account Processing`, `HB-APP-034 Payment Orchestration`, `HB-APP-039 Foreign Exchange Pricing and Booking`, `HB-APP-035 Payment Routing and Clearing`, `HB-APP-038 Correspondent Banking Management`, `HB-EXT-004 Cross-Border Financial Messaging Network`, `HB-EXT-005 Correspondent Banking Connectivity`, `HB-APP-036 Settlement and Nostro Management`, `HB-APP-037 Payment Investigations and Exceptions`, and finance or customer-status consumers as compact endpoints.
- Interfaces `HB-INT-015 Payment Entitlement Decision`, `HB-INT-026 Transaction Sanctions Screening`, `HB-INT-027 Funds and Account Control`, `HB-INT-036 Accepted Payment Command`, `HB-INT-038 Foreign Exchange Quote`, `HB-INT-037 Payment Clearing Instruction`, `HB-INT-105 Cross-Border Financial Message`, `HB-INT-065 Correspondent Settlement Instruction`, `HB-INT-066 Intraday Settlement Position Event`.
- Controls `HB-CTRL-02 Transaction Screening and Referral`, `HB-CTRL-14 Payment Instruction, Entitlement and Funds Validation`, `HB-CTRL-15 Payment Duplicate and Idempotency Control`, `HB-CTRL-16 Payment Clearing, Settlement and Nostro Break Control`, `HB-CTRL-17 Foreign-Exchange Price, Deal and Settlement Control`; accounting events `HB-ACC-14 Payment Settlement Recognised`, `HB-ACC-15 Correspondent Fee and Charge Recognised`, `HB-ACC-16 Foreign-Exchange Deal Recognised`; reconciliations `HB-REC-012 Payment Instruction to Processing Status`, `HB-REC-014 Settlement Account and Payment Ledger`, `HB-REC-015 Correspondent Cash and Nostro`, `HB-REC-016 Foreign-Exchange Trade and Settlement`.

## Required relationships

The channel submits to initiation; initiation sends `HB-INT-036` only after validation. Orchestration obtains entitlement, screening, funds control and optional `HB-INT-038`; it sends `HB-INT-037` to clearing. Clearing exchanges `HB-INT-105` through the logical messaging boundary and correspondent management sends `HB-INT-065` to settlement. Settlement evidence precedes governed posting and status. A message acknowledgement must not be labelled settlement finality.

## Main flow or structure

Use sequence groups `Accept`, `Control and optional FX`, `Route and exchange`, `Settle and post`, and `Reconcile and notify`. Place authority notes over pre-acceptance instruction, orchestration state and settlement or nostro position.

## Alternative and exception flows

Use `alt` fragments for failed entitlement or funds, screening referral, duplicate detected, no FX required, FX quote expired, route unavailable, external rejection or no response, settlement break, delayed posting, return or recall, and investigation. Preserve prior status and correlation identifiers on every exception.

## Scope

Scope is one illustrative cross-border payment.

## Exclusions

Exclude corridor rules, fee bearer, message profile, correspondent membership, cover or serial choice, settlement finality, PvP availability, cut-off values, physical protocols, journal entries and exact BIAN mappings.

## Accessibility requirements

Every participant has its exact ID and name except the actor and compact endpoints. External participants use dashed boundaries and an `unverified external arrangement` label. Messages include interface ID and verb phrase. Exception fragments use solid red labelled borders and textual outcomes; their message connectors remain solid. Minimum text size after placement is 12 pt on the spread.

## Source references

[CPMI-PAYMENT-GLOSSARY-2016], [CPMI-CORRESPONDENT-BANKING-2016], [CPMI-PVP-2023], [BIAN-SERVICE-LANDSCAPE-14], Horizon Bank payment catalogues.

## Chapter placement and caption

Place immediately after the narrative trace under `## Worked traceability: a cross-border payment with FX` and before the paragraph beginning `The example is intentionally incomplete.`

Publication caption: `Figure FIG-41-02. Cross-border payment and foreign-exchange sequence. It traces instruction acceptance, control, optional FX, routing, correspondent exchange, settlement and reconciliation while leaving corridor and finality choices unverified.`

## Publication target

Two-page spread, 9.0 by 7.0 inches.

## Review criteria

- At least fourteen participants or compact endpoints are visible in lifecycle order.
- All nine required interfaces use their catalogue producer and consumer directions.
- At least ten alternative or exception paths are visible.
- No external acknowledgement is labelled as settlement finality.
- Every controlled application participant has its exact ID and name.
- No clipping, overlap or text below 12 pt after placement occurs on the spread.
