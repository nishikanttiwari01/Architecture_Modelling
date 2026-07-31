# FIG-49-01: Full-stack BIAN traceability model

## Purpose

Show how one candidate Banking Industry Architecture Network (BIAN) mapping connects to controlled Horizon Bank business, application, information, integration, financial, control, operational and scenario evidence without becoming an implementation blueprint.

## Audience

Business, enterprise, solution, data, integration, risk and operations architects and BIAN mapping stewards.

## Question answered

How does a candidate BIAN mapping connect to controlled bank records and evidence, and where does uncertainty remain visible?

## Notation

PlantUML traceability view using labelled packages, dotted evidence relationships and `diagrams/styles/part-v-plantuml-style.puml`.

- Editable source: `diagrams/source/plantuml/FIG-49-01-full-stack-bian-traceability-model.puml`
- Publication export: `diagrams/exported/svg/FIG-49-01-full-stack-bian-traceability-model.svg`

## Required elements

- BIAN reference container: `BIAN Service Landscape 14.0`, plus `Exact BIAN object: unresolved`. It must be visually separate from Horizon Bank records.
- Candidate: `HB-BIAN-02 Payment Responsibility Candidate`, `Source Type: Author model`, `Confidence: Pending`, `Verification Status: Unverified`, `Gap: Exact BIAN 14.0 objects and many-to-many rationale pending`.
- Business: `HB-DOM-050 Payments`; `HB-CAP-050 Payment Management`; `HB-VS-04 Execute and Settle Transaction`; `HB-PROC-04 Execute and Settle Payments`; `HB-PRD-07 Payment and Cash Management`; `HB-ORG-28 Payment and Card Operations`.
- Applications: `HB-APP-033 Payment Initiation Service`; `HB-APP-034 Payment Orchestration`; `HB-APP-035 Payment Routing and Clearing`; `HB-APP-036 Settlement and Nostro Management`; `HB-APP-037 Payment Investigations and Exceptions`; `HB-APP-038 Correspondent Banking Management`; `HB-APP-039 Foreign Exchange Pricing and Booking`.
- Information and integration: `HB-DATA-08 Payments, Clearing and Settlement`; `HB-SOR-08 Payment Instruction and Processing Authority`; `HB-SOR-09 Settlement and Correspondent Position Authority`; `HB-INT-015 Payment Entitlement Decision`; `HB-INT-036 Accepted Payment Command`; `HB-INT-037 Payment Clearing Instruction`; `HB-INT-105 Cross-Border Financial Message`; `HB-EXT-004 Cross-Border Financial Messaging Network`; `HB-EXT-005 Correspondent Banking Connectivity`.
- Financial and control: `HB-ACC-14 Payment Settlement Recognised`; `HB-REC-012 Payment Instruction to Processing Status`; `HB-REC-014 Settlement Account and Payment Ledger`; `HB-REC-015 Correspondent Cash and Nostro`; `HB-CTRL-02 Transaction Screening and Referral`; `HB-CTRL-14 Payment Instruction, Entitlement and Funds Validation`; `HB-CTRL-15 Payment Duplicate and Idempotency Control`; `HB-CTRL-16 Payment Clearing, Settlement and Nostro Break Control`.
- Operations and scenario: `HB-CRIT-02 Make a Time-Critical Payment`; `HB-CRIT-05 Clear and Settle Payment Obligations`; `HB-TECH-009 Payments Processing Classification`; `HB-SCN-02 Execute Cross-Border Payment`; `HB-COV-009`.

## Required relationships

Use neutral labelled trace links: `scopes`, `requires`, `performed by`, `authoritative for`, `exchanges through`, `creates`, `tested by`, `controlled by`, `depends on`, `exercised in`, `indexed by` and `candidate reference`. The only relationship crossing from Horizon Bank to the BIAN container is dotted and labelled `candidate reference, Pending / Unverified`. Do not use `implements`, `equals`, `is` or any one-to-one mapping verb.

Preserve `HB-INT-015` from `HB-APP-010 Customer Entitlement and Mandate Service` to `HB-APP-034`; `HB-INT-036` from `HB-APP-033` to `HB-APP-034`; and `HB-INT-037` from `HB-APP-034` to `HB-APP-035` wherever endpoints are displayed.

## Main flow or structure

Use a vertical full-stack trace with five Horizon Bank bands: business and commercial; applications; information and interaction; finance and control; operations and scenario. Put the BIAN reference and candidate container to the left with one qualified dotted link into the business responsibility band. `HB-COV-009` sits at the bottom as an index, not proof of completeness.

## Alternative and exception flows

Show a small `Mapping conclusion` branch with `Strong fit`, `Partial overlap`, `Composite requirement` and `No useful match`; highlight no option as selected because verification is unresolved. Add a gap callout for exact BIAN objects and corridor-specific detail.

## Scope

Scope is one cross-border-payment traceability example.

## Exclusions

Exclude copied BIAN diagrams or definitions, exact Service Domain names not verified in the register, physical products, microservices, database or team mappings, deployment topology and claims that `HB-COV-009` proves full coverage.

## Accessibility requirements

Every band and semantic role has a text label and distinct border. Dotted lines mean candidate reference or evidence only and are defined in the legend. IDs and names remain visible. Element text is at least 14 pt and relationship text at least 12 pt.

## Source references

- `[BIAN-14-MAPPING-PV49-52]`
- `examples/horizon-bank/bian-mapping-register.md`
- `examples/horizon-bank/coverage-matrix.csv`
- `examples/horizon-bank/scenario-catalogue.md`
- governed Horizon Bank catalogue files cited by the listed IDs

## Chapter placement and publication caption

Place after the trace-dimension table in `### 6. Build the full-stack trace`, before `### 7. Test the mapping in scenarios`.

`Figure FIG-49-01. Full-stack trace for Horizon Bank's payment responsibility candidate. The BIAN relationship remains Pending and Unverified while the bank-owned business, application, information, financial, control and operational records remain explicit and many-to-many.`

## Page target

Two-page landscape spread, maximum live area 10.0 by 7.0 inches, with no critical content in the central 0.5-inch gutter band.

## Review criteria

- All required IDs and the exact candidate status fields appear.
- BIAN and Horizon Bank elements occupy separate labelled containers.
- No Service Domain name is invented and no relationship implies equivalence to an application, service, database or team.
- `HB-INT-015`, `HB-INT-036` and `HB-INT-037` directions are correct.
- Every stack band connects to `HB-SCN-02`; `HB-COV-009` is labelled `coverage index, not proof`.
- No more than ten connector crossings; none crosses the gutter or obscures text.
- No clipping or overlap and all text meets the size minima in greyscale.
