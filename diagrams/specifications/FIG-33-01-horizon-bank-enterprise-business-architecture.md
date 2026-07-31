# FIG-33-01: Horizon Bank enterprise business architecture

## Purpose

Provide a whole-bank navigation view that keeps stakeholder outcomes, value streams, capabilities, processes and accountable organisation records distinct while demonstrating how they connect through governed traceability.

## Audience

Business and enterprise architects, product and process owners, executives and governance reviewers.

## Question answered

How do outcomes, value streams, capabilities, processes and owners connect?

## Notation

- Notation: original Draw.io enterprise business-architecture landscape.
- Editable source: `diagrams/source/drawio/FIG-33-01-horizon-bank-enterprise-business-architecture.drawio`.
- Publication export: `diagrams/exported/svg/FIG-33-01-horizon-bank-enterprise-business-architecture.svg`.
- Layout target: two-page landscape spread, maximum live area 10.0 inches wide by 7.0 inches high, with a 0.5 inch centre gutter free of critical content.

## Required elements

Show all ten value streams: `HB-VS-01 Establish and Manage Relationship`, `HB-VS-02 Design and Manage Product`, `HB-VS-03 Acquire and Service Deposit or Account`, `HB-VS-04 Execute and Settle Transaction`, `HB-VS-05 Provide and Manage Credit`, `HB-VS-06 Safeguard and Service Assets`, `HB-VS-07 Manage Financial Position`, `HB-VS-08 Resolve Exception`, `HB-VS-09 Record, Reconcile and Report` and `HB-VS-10 Provide and Manage Trade Finance`.

Show all Level 1 capabilities, using exact IDs and names: `HB-CAP-001 Enterprise Direction and Governance`; `HB-CAP-010 Customer, Party, Sales and Service Management`; `HB-CAP-020 Product, Proposition and Pricing Management`; `HB-CAP-030 Deposit and Account Management`; `HB-CAP-040 Lending and Credit Management`; `HB-CAP-050 Payment Management`; `HB-CAP-060 Card and Merchant-Acquiring Management`; `HB-CAP-070 Corporate Banking, Cash Management and Trade Finance`; `HB-CAP-080 Wealth and Investment Management`; `HB-CAP-090 Securities, Custody and Asset Servicing`; `HB-CAP-100 Treasury, Markets and Balance-Sheet Management`; `HB-CAP-110 Finance, Accounting, Tax and Reporting`; `HB-CAP-120 Enterprise Risk Management`; `HB-CAP-130 Compliance, Financial Crime and Fraud Management`; `HB-CAP-140 Banking Operations and Service Management`; `HB-CAP-150 Channel, Communication, Content and Workflow Management`; `HB-CAP-160 Data, Analytics and Model Management`; `HB-CAP-170 Technology, Cyber Security and Resilience Management`; `HB-CAP-180 People, Supplier and Facilities Management`; and `HB-CAP-190 Legal, Audit and Corporate Secretariat Management`.

Show all 21 Level 1 process families as a compact indexed panel: `HB-PROC-01 Acquire and Manage Customers`; `HB-PROC-02 Originate and Service Deposits`; `HB-PROC-03 Originate and Manage Credit`; `HB-PROC-04 Execute and Settle Payments`; `HB-PROC-05 Record, Reconcile and Report`; `HB-PROC-06 Originate and Service Trade Finance`; `HB-PROC-07 Govern Products, Propositions and Pricing`; `HB-PROC-08 Issue, Process and Acquire Cards`; `HB-PROC-09 Advise and Manage Investments`; `HB-PROC-10 Safeguard and Service Securities`; `HB-PROC-11 Manage Treasury and Financial Position`; `HB-PROC-12 Govern Enterprise Risk`; `HB-PROC-13 Manage Compliance, Financial Crime and Fraud`; `HB-PROC-14 Plan, Execute and Improve Banking Operations`; `HB-PROC-15 Operate Channels, Communications and Workflows`; `HB-PROC-16 Govern and Use Data and Analytics`; `HB-PROC-17 Govern, Deliver and Operate Technology`; `HB-PROC-18 Manage People, Suppliers and Facilities`; `HB-PROC-19 Provide Legal, Secretariat and Independent Audit Services`; `HB-PROC-20 Set Direction and Govern Transformation`; and `HB-PROC-21 Manage Corporate Relationships and Cash Services`.

Show organisation groupings `HB-ORG-01 Group Board and Executive Governance`, `HB-ORG-02 Product and Business Management`, `HB-ORG-03 Banking Operations and Corporate Services`, `HB-ORG-04 Risk, Compliance and Assurance`, `HB-ORG-05 Finance and Treasury` and `HB-ORG-06 Technology, Data and Cyber Security`.

Use two unnumbered illustrative outcome labels: `Eligible person or organisation has a serviceable relationship` and `Valid transaction is settled, posted and communicated or enters governed repair`.

## Required relationships

The figure must highlight two exact threads above the complete portfolio panels.

- Relationship thread: the relationship outcome `progresses through` `HB-VS-01`; `HB-VS-01` `needs` `HB-CAP-010`; the capability is `performed through` `HB-PROC-01`; accountable and performing contribution comes from `HB-ORG-07 Customer, Sales, Channels and Service`, `HB-ORG-14 Compliance, Financial Crime and Conduct` and `HB-ORG-15 Banking Operations`.
- Transaction thread: the transaction outcome `progresses through` `HB-VS-04`, with repair through `HB-VS-08` and financial evidence through `HB-VS-09`; it `needs` `HB-CAP-050` and is `performed through` `HB-PROC-04`; accountability and performance use `HB-ORG-111 Payments Director Role`, `HB-ORG-28 Payment and Card Operations` and `HB-ORG-12 Finance, Accounting, Tax and Reporting`.
- Complete value-stream, capability and process panels are `governed navigation portfolios`. Do not invent a complete many-to-many cross-map that is not stored in the catalogues.
- Organisation links use `accountable for`, `performs` or `provides independent oversight`, never generic `owns` where the responsibility type differs.

## Main flow or structure

Place the two outcome threads across the upper third. Place complete value-stream, Level 1 capability and Level 1 process panels below as separate labelled model types. Put organisation groupings in a side panel. Use drill-down references to `FIG-33-02` and the catalogue files rather than connector lines between every portfolio item.

## Alternative and exception flows

The transaction thread must branch visibly through `HB-VS-08` for governed repair and rejoin only after a resolved outcome. No other behavioural exception sequence belongs in this enterprise structural view.

## Scope

Whole-bank business-architecture navigation at Level 1, plus two controlled teaching threads.

## Exclusions

- Detailed process sequence, capability heat scores, application or data architecture, BIAN object mappings and physical design.
- Uncontrolled outcome IDs, invented portfolio relationships or one generic owner.
- A claim that a capability, process, organisation unit or value stream is equivalent to another model type.

## Accessibility requirements

Every panel states its model type. IDs remain visible beside exact names. The two trace threads use numbered steps and verb-labelled connectors. Repeated items in a thread and portfolio panel must state `same governed record`. The centre gutter contains no identifier, outcome, relationship label, exception branch or legend key. Minimum final sizes are 14 pt for panel and element labels and 12 pt for relationships and legend.

## Source references

- `[OPEN-GROUP-BIZARCH-GUIDES-2022]`
- `examples/horizon-bank/value-streams.md`, `capabilities.md`, `processes.md` and `organisation-and-roles.md`.

## Chapter placement and publication caption

Place after the final paragraph in Chapter 33, section `Keep the business concepts separate`, and before `Stakeholder outcomes provide direction`.

Publication caption: `Figure FIG-33-01. Horizon Bank enterprise business architecture. It keeps outcomes, value streams, Level 1 capabilities, process families and accountable organisation records distinct, then connects them through two governed teaching threads.`

## Review criteria

- All ten value streams, 20 Level 1 capabilities and 21 Level 1 process families are present with exact IDs and names.
- Both teaching threads reproduce the chapter records and relationship meanings exactly.
- Complete portfolio panels do not imply an undocumented cross-map.
- The exception stream is visible in the transaction thread, and ownership types use qualified verbs.
- At 10.0 inches wide, every ID and name remains at least 12 pt, no critical content enters the gutter, no text overlaps, and each teaching thread has at most one connector crossing.
