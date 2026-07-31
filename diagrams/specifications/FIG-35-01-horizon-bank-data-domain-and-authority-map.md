# FIG-35-01: Horizon Bank data-domain and authority map

## Purpose

Show the information Horizon Bank governs, selected lifecycle-qualified authorities and the controlled path from operational facts through accounting, reconciliation, analytics and reporting.

## Audience

Business, data, application, risk, finance and reporting architects, plus data owners and stewards.

## Question answered

What information is governed, authoritative, reconciled and reported?

## Notation

- Notation: original PlantUML conceptual data-domain and authority view.
- Editable source: `diagrams/source/plantuml/FIG-35-01-horizon-bank-data-domain-and-authority-map.puml`.
- Publication export: `diagrams/exported/svg/FIG-35-01-horizon-bank-data-domain-and-authority-map.svg`.
- Layout target: two-page landscape spread, maximum live area 10.0 inches wide by 7.0 inches high, with a 0.5 inch centre gutter free of critical content.

## Required elements

Show all 20 data domains with full IDs and names: `HB-DATA-01 Party and Customer`; `HB-DATA-02 Product and Agreement`; `HB-DATA-03 Account and Transaction`; `HB-DATA-04 Credit and Collateral`; `HB-DATA-05 Finance and Accounting`; `HB-DATA-06 Case, Document and Evidence`; `HB-DATA-07 Trade Finance`; `HB-DATA-08 Payments, Clearing and Settlement`; `HB-DATA-09 Cards and Merchant Acquiring`; `HB-DATA-10 Wealth, Advice and Portfolio`; `HB-DATA-11 Securities, Custody and Asset Servicing`; `HB-DATA-12 Treasury, Markets, Funding, Liquidity and Capital`; `HB-DATA-13 Enterprise Risk and Models`; `HB-DATA-14 Compliance, Financial Crime and Fraud`; `HB-DATA-15 Reference and Market Data`; `HB-DATA-16 Regulatory, Statutory, Tax and Management Reporting`; `HB-DATA-17 Workforce, Supplier and Facilities`; `HB-DATA-18 Technology Service, Configuration and Observability`; `HB-DATA-19 Security, Identity and Access`; and `HB-DATA-20 Customer Interaction and Communication`.

Use representative authority anchors: `HB-SOR-01 Party Identity Authority`, `HB-SOR-02 Deposit Account Authority`, `HB-SOR-08 Payment Instruction and Processing Authority`, `HB-SOR-09 Settlement and Correspondent Position Authority`, `HB-SOR-04 General Ledger Authority`, `HB-SOR-22 Reconciliation Break Authority` and `HB-SOR-24 Regulatory Return Authority`.

Use exact application responsibilities: `HB-APP-015 Party Master and Customer Information`, `HB-APP-020 Deposit Account Processing`, `HB-APP-033 Payment Initiation Service`, `HB-APP-034 Payment Orchestration`, `HB-APP-036 Settlement and Nostro Management`, `HB-APP-038 Correspondent Banking Management`, `HB-APP-059 General Ledger`, `HB-APP-060 Enterprise Reconciliation`, `HB-APP-081 Enterprise Analytical Data Platform`, `HB-APP-082 Regulatory Data Platform`, `HB-APP-062 Regulatory Reporting` and `HB-APP-063 Management Reporting and Performance`.

## Required relationships

- Data domains `group information by business meaning and accountability`; they do not contain applications or databases.
- Each representative `HB-SOR-*` record `qualifies authority for` its stated concept, purpose and lifecycle and `is supported by` its governed application responsibility.
- `HB-SOR-08` moves from `HB-APP-033` before acceptance to `HB-APP-034` for governed execution status; `HB-SOR-09` separately covers settlement and correspondent positions through `HB-APP-036` and `HB-APP-038`.
- Operational facts `produce recognised accounting consequences for` `HB-APP-059` under `HB-SOR-04`; do not show all technical events as accounting events.
- `HB-APP-060` `compares independently meaningful populations and owns break state under` `HB-SOR-22`, but `returns correction to` the relevant source authority.
- `HB-APP-081` and `HB-APP-082` `derive governed analytical or reporting datasets from` operational and accounting authorities while retaining lineage.
- `HB-APP-062` `owns the authorised submitted return version under` `HB-SOR-24`; `HB-APP-063` produces governed management views. Neither becomes the original operational authority.

## Main flow or structure

Use three areas: a complete grouped map of the 20 data domains; a central authority strip with the seven representative `HB-SOR-*` records; and a right-hand flow from operational authority to accounting, reconciliation, analytical publication and reporting. Keep the 0.5 inch centre gutter between the domain map and authority/flow area.

## Alternative and exception flows

Show three explicit loops: `late adjustment retains effective and recording time`, `rejected record returns to owned repair`, and `reconciliation break returns correction to source authority`. None may point from reconciliation or analytics directly to overwrite an operational record.

## Scope

Conceptual enterprise data-domain coverage and representative qualified-authority patterns.

## Exclusions

- Physical schemas, attributes, storage products, a complete mapping of all 25 `HB-SOR-*` records or unverified BIAN objects.
- A claim that one application or analytical platform is the source of truth for every data item.
- Invented lineage interfaces, thresholds, legal-entity variants or retention periods.

## Accessibility requirements

Every domain and authority shows a full ID and name. Use data-store or information-role shapes, authority labels and line verbs as non-colour cues. Exception loops include explicit words. The centre gutter contains no IDs, arrowheads or legend keys. Minimum final text is 14 pt for domains and authorities and 12 pt for relationships and notes.

## Source references

- `[BCBS-239]`
- `[W3C-PROV-DM-2013]`
- `[BIAN-SERVICE-LANDSCAPE-14]`
- `examples/horizon-bank/data-domains.md`, `systems-of-record.md`, `applications.md` and `reconciliations.md`.

## Chapter placement and publication caption

Place after the final paragraph in Chapter 35, section `Key conceptual distinctions`, and before `Information categories can overlap`.

Publication caption: `Figure FIG-35-01. Horizon Bank data-domain and authority map. It presents all 20 governed data domains and a representative path from lifecycle-qualified operational authority through accounting, reconciliation, analytics and reporting, including controlled correction loops.`

## Review criteria

- All 20 data-domain IDs and names are present exactly once and match `data-domains.md`.
- The seven representative authorities are qualified by concept and lifecycle, not assigned to a whole application without scope.
- Operational, accounting, reconciliation, analytical and reporting responsibilities remain distinct.
- No correction arrow grants reconciliation or analytics authority to overwrite a source.
- At 10.0 inches wide, all text remains at least 12 pt, no critical content enters the gutter, no label is clipped or overlaps, and each exception loop has a unique readable route.
