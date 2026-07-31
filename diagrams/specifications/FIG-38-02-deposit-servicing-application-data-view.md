# FIG-38-02: Deposit servicing application and data view

## Purpose

Show how logical application responsibilities keep deposit agreement, booked account state, calculations, statements and financial books consistent without treating them as one record.

## Audience

Application, data, finance, operations and deposit-product stakeholders.

## Question answered

Which responsibilities control balances, interest, fees, statements and correspondence?

## Notation

PlantUML conceptual application-and-information view using the Part V shared style. Editable source: `diagrams/source/plantuml/FIG-38-02-deposit-servicing-application-data-view.puml`. Publication export: `diagrams/exported/svg/FIG-38-02-deposit-servicing-application-data-view.svg`.

## Required elements

- Business and product context: `HB-PRD-01 Deposits and Accounts`, `HB-PRD-02 Transaction Account`, `HB-PRD-03 Term Deposit`, `HB-VS-03`.
- Applications: `HB-APP-010 Customer Entitlement and Mandate Service`, `HB-APP-013 Enterprise Product Catalogue`, `HB-APP-014 Pricing and Fee Management`, `HB-APP-020 Deposit Account Processing`, `HB-APP-021 Interest and Fee Accrual`, `HB-APP-022 Statement and Correspondence Management`, `HB-APP-058 Product Subledger Platform`, `HB-APP-059 General Ledger`, `HB-APP-060 Enterprise Reconciliation`, `HB-APP-073 Notification and Communications Hub`.
- Information concepts: Product Definition, Price Plan, Agreement, Deposit Account, Balance Type, Hold or Reservation, Posting, Accrual Result, Statement and Delivery Status.
- Authorities: `HB-SOR-02 Deposit Account Authority` and `HB-SOR-04 General Ledger Authority`; explicitly label product-definition, price-plan, calculation, rendered-statement and communication-delivery authorities at their applications.
- Interfaces `HB-INT-019 Deposit Price Retrieval`, `HB-INT-027 Funds and Account Control`, `HB-INT-028 Deposit Accrual Event`, `HB-INT-052 Customer Communication Request`, and `HB-INT-082 Subledger Journal Batch`.

## Required relationships

Use labelled arrows `governs`, `retrieves`, `books`, `calculates`, `publishes`, `composes`, `posts`, `compares` and `delivers`. Show `Product Definition -> Agreement -> Deposit Account`, `Party -> Account Role -> Deposit Account`, and `Deposit Account -> Posting/Balance/Hold`. Show reconciliation as comparison of sources, not authority transfer. Annotate `HB-INT-028` as published to the event platform, with downstream consumption outside scope.

## Main flow or structure

Use four horizontal responsibility bands: product and permission; servicing and calculation; communication; accounting and reconciliation. Place the governed information concepts beside their authority, with a narrow legend explaining authoritative versus derived or working copies.

## Alternative and exception flows

Show failed accrual and controlled rerun, waived or reversed fee, delayed statement, failed delivery, rejected or duplicate accounting event, and reconciliation break with authorised repair. Use solid red labelled exception connectors and name the owner of repair; do not invent automatic correction.

## Scope

Scope is logical deposit servicing and information authority.

## Exclusions

Exclude detailed opening sequence, payment-clearing flow, physical databases, accounting debit and credit rules, rate or fee values, tax and jurisdiction rules, vendor products and BIAN-to-application equivalence.

## Accessibility requirements

Each element carries an ID, name and semantic stereotype. Information authority is indicated by both a database or square shape and an `authority` label. Exception connectors are solid red and labelled; dashed styling is reserved for asynchronous or dependency relationships. The legend must remain readable in greyscale. Minimum text size after placement is 12 pt on the spread.

## Source references

[BIAN-SERVICE-LANDSCAPE-14], Horizon Bank deposit product, application, interface, data, authority, accounting-event, reconciliation and control catalogues.

## Chapter placement and caption

Place immediately after the application table under `## Application architecture` and before the paragraph beginning `This is not an argument for eleven purchased products.`

Publication caption: `Figure FIG-38-02. Deposit servicing application and data view. It shows the separate authorities for product terms, booked account state, calculations, statements, ledger balances and delivery evidence, together with the controls that keep them aligned.`

## Publication target

Two-page spread, 9.0 by 7.0 inches.

## Review criteria

- All ten application responsibilities and both `HB-SOR-*` authorities are visible.
- At least nine named information concepts are attached to a responsible application.
- Every interface direction matches the catalogue.
- Reconciliation has no write arrow to an authoritative source.
- At least four exception or repair paths are visible and labelled.
- No text is clipped, overlaps, or falls below 12 pt after placement on the spread.
