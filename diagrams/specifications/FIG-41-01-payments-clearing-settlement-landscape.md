# FIG-41-01: Payments, clearing and settlement landscape

## Purpose

Orient readers across payment initiation, orchestration, clearing arrangements, correspondent relationships, payment-related foreign exchange, settlement and investigation.

## Audience

Payments, treasury, settlement, financial-crime, operations and architecture stakeholders.

## Question answered

How do payment types, clearing arrangements, correspondents, foreign exchange and settlement fit together?

## Notation

Editable Draw.io landscape using the Part V palette and shape conventions. Editable source: `diagrams/source/drawio/FIG-41-01-payments-clearing-settlement-landscape.drawio`. Publication export: `diagrams/exported/svg/FIG-41-01-payments-clearing-settlement-landscape.svg`.

## Required elements

- Business context `HB-DOM-050 Payments`, Level 2 domains `HB-DOM-051 Payment Initiation and Execution`, `HB-DOM-052 Clearing, Settlement and Correspondent Banking`, `HB-DOM-053 Payment Liquidity and Foreign Exchange`, `HB-DOM-054 Payment Investigations and Reporting`, `HB-PRD-07 Payment and Cash Management`, `HB-VS-04 Execute and Settle Transaction`, and `HB-PROC-04 Execute and Settle Payments`.
- Applications `HB-APP-033 Payment Initiation Service`, `HB-APP-034 Payment Orchestration`, `HB-APP-035 Payment Routing and Clearing`, `HB-APP-036 Settlement and Nostro Management`, `HB-APP-037 Payment Investigations and Exceptions`, `HB-APP-038 Correspondent Banking Management`, `HB-APP-039 Foreign Exchange Pricing and Booking`, `HB-APP-018 Name and Sanctions Screening`, `HB-APP-020 Deposit Account Processing`.
- External networks `HB-EXT-001 High-Value Payment Network`, `HB-EXT-002 Retail Payment Clearing Network`, `HB-EXT-003 Immediate Payment Network`, `HB-EXT-004 Cross-Border Financial Messaging Network`, `HB-EXT-005 Correspondent Banking Connectivity`.
- Interfaces `HB-INT-036 Accepted Payment Command`, `HB-INT-037 Payment Clearing Instruction`, `HB-INT-038 Foreign Exchange Quote`, `HB-INT-062 Domestic Retail Clearing Exchange`, `HB-INT-063 High-Value Payment Exchange`, `HB-INT-064 Immediate Payment Exchange`, `HB-INT-065 Correspondent Settlement Instruction`, `HB-INT-105 Cross-Border Financial Message`.
- Authorities `HB-SOR-08 Payment Instruction and Processing Authority` and `HB-SOR-09 Settlement and Correspondent Position Authority`; reconciliations `HB-REC-012 Payment Instruction to Processing Status`, `HB-REC-013 Payment Clearing Submission and Response`, `HB-REC-014 Settlement Account and Payment Ledger`, `HB-REC-015 Correspondent Cash and Nostro`, `HB-REC-016 Foreign-Exchange Trade and Settlement`.

## Required relationships

Show initiation feeding orchestration, screening and funds-control dependencies, orchestration releasing clearing, clearing selecting a logical external route, correspondent management governing eligibility, settlement managing obligations and nostro positions, and investigations receiving unresolved cases. Separate cross-border messaging (`HB-EXT-004`) from correspondent settlement connectivity (`HB-EXT-005`). Label all network nodes `logical external boundary, membership and finality unverified`.

## Main flow or structure

Use three horizontal bands: customer and payment types; Horizon Bank responsibilities; external clearing, messaging and correspondent boundaries. A lower evidence band distinguishes instruction status, clearing response, settlement evidence, accounting consequence and reconciliation.

## Alternative and exception flows

Show rejected or referred screening, duplicate instruction, unavailable route, missing acknowledgement, return or recall, delayed internal posting, correspondent or nostro break, and FX quote expiry. Exceptions route to `HB-APP-037` or the named control owner rather than disappearing.

## Scope

Scope is a logical landscape across internal book transfer, retail, immediate, high-value and cross-border payment contexts.

## Exclusions

Exclude network membership, message profile, clearing mechanism, settlement finality, legal opinion, cut-off values, physical endpoints, journal entries and exact BIAN mappings.

## Accessibility requirements

Each band and element has a textual category label and border cue. External parties use dashed boundaries. Exceptions use solid red labelled connectors or solid red labelled callout borders. Direction and interaction type are explicit. Minimum text size after placement is 12 pt on the spread.

## Source references

[CPMI-PAYMENT-GLOSSARY-2016], [CPMI-CORRESPONDENT-BANKING-2016], [CPMI-PVP-2023], [BIAN-SERVICE-LANDSCAPE-14], Horizon Bank payment catalogues.

## Chapter placement and caption

Place immediately after the Level 2 domain table under `## What is the payment domain?` and before `### Payment roles and artefacts`.

Publication caption: `Figure FIG-41-01. Payments, clearing and settlement landscape. It separates payment instruction, control, clearing, correspondent, foreign-exchange, settlement and investigation responsibilities and keeps external-network membership and finality as explicit gaps.`

## Publication target

Two-page spread, 9.0 by 7.0 inches.

## Review criteria

- All nine internal applications, five external networks and two authorities are visible.
- Cross-border messaging and correspondent connectivity are distinct boxes and paths.
- Each external network includes the unverified-boundary label.
- At least seven exception paths are shown with owners.
- No line is labelled only `integrates with`, and no network mechanism or finality rule is asserted.
- No text is below 12 pt after placement on the spread and no more than three lines cross at one point.
