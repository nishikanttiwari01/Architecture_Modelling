# FIG-32-01: Full-service bank operating model

## Purpose

Orient readers to the front-to-back responsibilities of a full-service banking group, including customer service, product and transaction fulfilment, independent control, finance, shared operations and external infrastructure.

## Audience

Readers with software experience and limited banking experience, plus business, enterprise and operating-model architects.

## Question answered

How do customers, business lines, control functions, finance and external infrastructures work together?

## Notation

- Notation: original Draw.io layered explanatory view.
- Editable source: `diagrams/source/drawio/FIG-32-01-full-service-bank-operating-model.drawio`.
- Publication export: `diagrams/exported/svg/FIG-32-01-full-service-bank-operating-model.svg`.
- Layout target: two-page landscape spread, maximum live area 10.0 inches wide by 7.0 inches high, with a 0.5 inch centre gutter free of critical content.

## Required elements

- Bank scope: `HB-BANK-01 Horizon Bank Group`.
- Legal entities: `HB-LE-01 Horizon Bank Group Holdings`, `HB-LE-02 Horizon Bank Country Bank` and `HB-LE-03 Horizon Shared Services`.
- Customer segments: `HB-SEG-01 Retail`, `HB-SEG-02 SME`, `HB-SEG-03 Commercial and Corporate`, `HB-SEG-04 Private Banking` and `HB-SEG-05 Institutional`.
- Business lines: `HB-BL-01 Retail Banking`, `HB-BL-02 Business and Corporate Banking`, `HB-BL-03 Wealth and Securities` and `HB-BL-04 Treasury and Markets`.
- Product families: `HB-PRD-01 Deposits and Accounts`, `HB-PRD-04 Credit`, `HB-PRD-07 Payment and Cash Management`, `HB-PRD-08 Cards and Merchant Services`, `HB-PRD-09 Trade Finance` and `HB-PRD-10 Investment, Advisory and Custody`.
- Accountable groupings: `HB-ORG-02 Product and Business Management`, `HB-ORG-03 Banking Operations and Corporate Services`, `HB-ORG-04 Risk, Compliance and Assurance`, `HB-ORG-05 Finance and Treasury` and `HB-ORG-06 Technology, Data and Cyber Security`.
- Cross-cutting repair stream: `HB-VS-08 Resolve Exception`; financial evidence stream: `HB-VS-09 Record, Reconcile and Report`.
- External context, shown as selected governed classes rather than named providers: `HB-EXT-001 High-Value Payment Network`, `HB-EXT-004 Cross-Border Financial Messaging Network`, `HB-EXT-006 Card Scheme Network`, `HB-EXT-009 Securities Depository and Custody Connectivity`, `HB-EXT-010 Market and Reference Data Connectivity`, `HB-EXT-015 Prudential and Conduct Reporting Gateway` and `HB-EXT-016 Trade Finance Messaging Network`.

Front office, middle office and back office are explanatory responsibility patterns and must be labelled as patterns, not governed organisation records.

## Required relationships

- Segments `receive service through` the four business lines; do not assign one segment exclusively to one line.
- Business lines `offer` the applicable product families under an explicit legal-entity boundary.
- Front-office responsibilities `originate and service`; middle-office responsibilities `measure, challenge or control`; back-office responsibilities `confirm, settle, record, reconcile and service`.
- `HB-ORG-04` `provides independent oversight and challenge to` business and operational responsibilities.
- `HB-ORG-05` `records, reconciles, reports and manages financial position for` the applicable legal entity.
- `HB-ORG-06` `enables and operates technology, data and cyber responsibilities for` all operating layers.
- `HB-ORG-03` `performs controlled fulfilment and repair through` `HB-VS-08`.
- External classes exchange `clearing/settlement`, `financial message`, `card`, `custody`, `market/reference data`, `regulatory submission` or `trade-finance message` flows, using the exact interaction label applicable to each class.

## Main flow or structure

Use a left-to-right customer-to-external-infrastructure reading direction. Put the three legal entities as explicit scope bands. Place front, middle and back office as responsibility-pattern columns inside `HB-LE-02`; place shared-service performance in `HB-LE-03` without transferring legal-entity accountability. Show risk/control, finance/treasury and technology/data/cyber as transverse bands rather than final process steps.

## Alternative and exception flows

Show an assisted-service route into the front-office pattern and an exception/repair loop through `HB-VS-08` and `HB-ORG-03`. Show that an external rejection or unavailable infrastructure can enter the repair loop. Do not define a jurisdiction-specific procedure or recovery duration.

## Scope

Conceptual whole-bank operating responsibilities for the fictional Horizon Bank group.

## Exclusions

- A detailed organisation chart, process sequence, application landscape or physical deployment.
- Product variants, country-specific rules, vendor/provider names and network memberships.
- Numerical capital, liquidity, service, volume or recovery values.
- Any assertion that a business line, product, legal entity or application is the same boundary.

## Accessibility requirements

Every layer and legal-entity boundary has a text heading. Office-pattern columns use labels and border treatment as well as colour. Relationship labels remain horizontal. The centre gutter contains only background or non-critical connector segments. Minimum final sizes are 14 pt for group labels and 12 pt for relationship labels and the legend. Accessibility text must describe the normal front-to-back path and the exception/repair path.

## Source references

- `[BCBS-CORE-PRINCIPLES-2024-PV32]`
- `[BCBS-OPERATIONAL-RESILIENCE-2021]`
- `[IFRS-CONCEPTUAL-FRAMEWORK-2018]`
- `examples/horizon-bank/bank-profile.md`, `legal-entities.md`, `customer-segments.md`, `business-lines.md`, `products.md`, `organisation-and-roles.md` and `external-networks.md`.

## Chapter placement and publication caption

Place after the final paragraph in Chapter 32, section `Front, middle and back office are responsibility patterns`, and before `Connected lifecycles explain the bank`.

Publication caption: `Figure FIG-32-01. Full-service bank operating model. It connects Horizon Bank's customer segments and business lines to front-, middle- and back-office responsibility patterns, legal-entity accountability, independent control, finance, shared services and selected external infrastructures.`

## Review criteria

- All five segments, four business lines, three legal entities and six named product families are present with exact IDs and names.
- Risk/control, finance/treasury, technology/data/cyber, exception repair and external infrastructure remain visible and are not hidden under `support`.
- Shared-service performance does not visually transfer accountability away from `HB-LE-02`.
- The model remains conceptual and contains no application or BIAN equivalence.
- At 10.0 inches wide, all text remains at least 12 pt, no critical label or arrowhead enters the 0.5 inch gutter, no text is clipped or overlapping, and no connector crosses more than one transverse responsibility band without a label.
