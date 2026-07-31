# FIG-34-02: Cross-border payment application trace

## Purpose

Trace one corporate cross-border payment through customer access, payment acceptance, control, foreign exchange, routing, external messaging, correspondent, settlement, liquidity, investigation and reconciliation responsibilities.

## Audience

Application and integration architects, payments practitioners, operations and control reviewers.

## Question answered

Which applications and interfaces initiate, control, clear, settle and reconcile a payment?

## Notation

- Notation: original PlantUML sequence diagram.
- Editable source: `diagrams/source/plantuml/FIG-34-02-cross-border-payment-application-trace.puml`.
- Publication export: `diagrams/exported/svg/FIG-34-02-cross-border-payment-application-trace.svg`.
- Layout target: single page, maximum live area 4.5 inches wide by 7.0 inches high.

## Required elements

- `HB-APP-006 Corporate Digital Banking`, `HB-APP-008 Customer Identity and Access Management`, `HB-APP-010 Customer Entitlement and Mandate Service`, `HB-APP-018 Name and Sanctions Screening`, `HB-APP-020 Deposit Account Processing`, `HB-APP-033 Payment Initiation Service`, `HB-APP-034 Payment Orchestration`, `HB-APP-035 Payment Routing and Clearing`, `HB-APP-036 Settlement and Nostro Management`, `HB-APP-037 Payment Investigations and Exceptions`, `HB-APP-038 Correspondent Banking Management`, `HB-APP-039 Foreign Exchange Pricing and Booking`, `HB-APP-056 Funding and Liquidity Management` and `HB-APP-060 Enterprise Reconciliation`.
- `HB-EXT-004 Cross-Border Financial Messaging Network`.
- `HB-INT-011 Corporate Customer Authentication`, `HB-INT-025 Corporate Payment Initiation`, `HB-INT-036 Accepted Payment Command`, `HB-INT-015 Payment Entitlement Decision`, `HB-INT-026 Transaction Sanctions Screening`, `HB-INT-027 Funds and Account Control`, `HB-INT-038 Foreign Exchange Quote`, `HB-INT-037 Payment Clearing Instruction`, `HB-INT-105 Cross-Border Financial Message` and `HB-INT-066 Intraday Settlement Position Event`.
- `HB-REC-012 Payment Instruction to Processing Status`, `HB-REC-013 Payment Clearing Submission and Response`, `HB-REC-014 Settlement Account and Payment Ledger`, `HB-REC-015 Correspondent Cash and Nostro` and `HB-REC-016 Foreign-Exchange Trade and Settlement`.

## Required relationships

- The corporate user accesses `HB-APP-006`; the channel consumes `HB-INT-011` from `HB-APP-008` and `HB-INT-025` from `HB-APP-033`.
- After acceptance, `HB-APP-033` sends `HB-INT-036` to `HB-APP-034`.
- `HB-APP-034` consumes `HB-INT-015` from `HB-APP-010`, `HB-INT-026` from `HB-APP-018`, `HB-INT-027` from `HB-APP-020` and, when foreign exchange is required, `HB-INT-038` from `HB-APP-039`.
- `HB-APP-034` sends `HB-INT-037` to `HB-APP-035`; `HB-APP-035` exchanges `HB-INT-105` through `HB-EXT-004`.
- The hand-offs from clearing to `HB-APP-038` and `HB-APP-036` are labelled `governed interface pending`; no `HB-INT-*` is invented.
- `HB-APP-036` emits `HB-INT-066` to `HB-APP-056`.
- `HB-APP-060` performs the five listed reconciliations against the applicable payment, clearing, correspondent, settlement and foreign-exchange populations. The interfaces into reconciliation are shown as catalogue gaps unless an exact record exists.

## Main flow or structure

Use grouped sequence participants: `Channel and identity`, `Payment control and orchestration`, `Clearing, correspondent and settlement`, and `Finance and repair`. Number the main sequence. Use the API provider-to-consumer direction from the interface catalogue even where the visual request begins with the customer.

## Alternative and exception flows

Include `alt` branches for screening referral, clearing or external-network rejection, delayed settlement and reconciliation break. All branches hand controlled work to `HB-APP-037` or an explicitly labelled `finance reconciliation owner`; they must not disappear into an integration platform. A retry must preserve payment identity and duplicate control, but the figure must not invent retry counts or timeouts.

## Scope

One logical cross-border-payment application and interface trace.

## Exclusions

- Customer-facing screen flow, detailed BPMN work, message schemas, rail-specific rules, provider membership or settlement-finality claims.
- Accounting journal detail, physical deployment and quantitative service targets.
- Invented interfaces for clearing-to-correspondent, settlement, reconciliation or customer status.

## Accessibility requirements

Every message includes its `HB-INT-*` ID and short name. Catalogue gaps are dashed and explicitly labelled `pending`; exception frames include words as well as the exception accent. Minimum final sizes are 14 pt for participant labels and 12 pt for message and note text. Accessibility text must read the normal and four exception paths in order.

## Source references

- `[BCBS-OPERATIONAL-RESILIENCE-2021]`
- `examples/horizon-bank/applications.md`, `interfaces.md`, `external-networks.md` and `reconciliations.md`.

## Chapter placement and publication caption

Place after the final paragraph in Chapter 34, section `Worked trace: execute a cross-border payment`, and before `Current, target and transition views`.

Publication caption: `Figure FIG-34-02. Cross-border payment application trace. It follows a corporate payment through governed application and interface responsibilities, marks unmodelled hand-offs as gaps, and routes screening, clearing, settlement and reconciliation exceptions to owned repair.`

## Review criteria

- All listed application, interface, external-network and reconciliation records match the catalogues exactly.
- API arrows follow provider-to-consumer semantics; command, message and event arrows follow producer-to-consumer semantics.
- The two clearing/settlement hand-off gaps and reconciliation-input gaps are explicit and contain no invented IDs.
- Screening referral, network rejection, delayed settlement and reconciliation-break ownership are visible.
- At 4.5 inches wide, all text remains at least 12 pt, no message overlaps a lifeline, no note is clipped, and the normal sequence can be followed without crossing more than one return message.
