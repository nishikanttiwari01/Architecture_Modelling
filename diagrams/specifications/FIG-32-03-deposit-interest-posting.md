# FIG-32-03: Deposit interest posting

## Purpose

Explain the distinct business-day, product-term, balance, calculation, accounting, reconciliation and customer-communication responsibilities behind one deposit-interest amount.

## Audience

Banking practitioners, architects, finance and operations teams, and readers new to bank accounting flows.

## Question answered

What business-day, calculation, posting, accounting and communication responsibilities participate?

## Notation

- Notation: original PlantUML sequence diagram.
- Editable source: `diagrams/source/plantuml/FIG-32-03-deposit-interest-posting.puml`.
- Publication export: `diagrams/exported/svg/FIG-32-03-deposit-interest-posting.svg`.
- Layout target: single page, maximum live area 4.5 inches wide by 7.0 inches high.

## Required elements

- `HB-APP-013 Enterprise Product Catalogue` and `HB-APP-014 Pricing and Fee Management`, under `HB-SOR-05 Product Definition and Price Authority`.
- `HB-APP-020 Deposit Account Processing`, under `HB-SOR-02 Deposit Account Authority`.
- `HB-APP-021 Interest and Fee Accrual`.
- `HB-APP-076 Enterprise Event Streaming Platform`.
- `HB-APP-058 Product Subledger Platform`.
- `HB-APP-059 General Ledger`, under `HB-SOR-04 General Ledger Authority`.
- `HB-APP-060 Enterprise Reconciliation`.
- `HB-APP-022 Statement and Correspondence Management`.
- `HB-INT-019 Deposit Price Retrieval`, `HB-INT-028 Deposit Accrual Event` and `HB-INT-082 Subledger Journal Batch`.
- `HB-ACC-01 Deposit Interest Accrued`.
- `HB-REC-004 Deposit Interest Accrual`, `HB-REC-030 Subledger to General Ledger` and `HB-REC-006 Customer Statement Completeness`.
- `HB-CTRL-09 Deposit Interest and Fee Calculation`, `HB-CTRL-28 Accounting-Event Completeness and Mapping` and `HB-CTRL-43 Customer Statement and Communication Completeness`.
- An unnumbered actor labelled `Business-day schedule`, which is an explanatory trigger rather than a governed catalogue record.

## Required relationships

- `HB-APP-014` provides `HB-INT-019` to `HB-APP-020`, with product context from `HB-APP-013` shown as governed context rather than an invented interface.
- The business-day schedule `triggers governed accrual processing` in `HB-APP-021`.
- `HB-APP-020` supplies calculation inputs to `HB-APP-021` through a dashed connector labelled `governed calculation input; interface record pending`. Do not invent an `HB-INT-*` value.
- `HB-APP-021` emits `HB-INT-028` to `HB-APP-076`; label `HB-ACC-01` as the business/accounting consequence carried by the trace, not as the transport message.
- The downstream consumer from `HB-APP-076` to `HB-APP-058` is labelled `event-consumer interface pending in catalogue`; do not draw it as a governed production interface.
- `HB-APP-058` provides `HB-INT-082` to `HB-APP-059`.
- `HB-APP-060` performs `HB-REC-004`, `HB-REC-030` and `HB-REC-006` against the applicable populations.
- `HB-APP-022` produces customer communication after the governed posting outcome; label its upstream interface `pending in catalogue`.
- Attach the three controls to calculation, accounting-event mapping and communication completeness respectively.

## Main flow or structure

Use a top-to-bottom numbered sequence grouped into `Terms and account`, `Calculation and transport`, `Accounting and reconciliation`, and `Customer communication`. Authority records appear as notes above their application responsibility. Keep the event platform visibly a carrier, not the owner of deposit-interest meaning.

## Alternative and exception flows

Include an `alt` fragment for a rejected or missing accounting message. The path must stop silent completion, preserve the customer/accounting state difference, create owned repair work, replay only within duplicate controls and require `HB-REC-004` and `HB-REC-030` before closure. Because no governed repair-case interface is named in the catalogue, label the hand-off `owned repair path; interface pending`.

## Scope

One qualitative deposit-interest accrual and posting trace for Horizon Bank.

## Exclusions

- Interest rates, calculation formulae, calendars, cut-off times, journal amounts or accounting-policy claims.
- A claim that the event platform or analytical platform is authoritative for the deposit balance or accounting books.
- Invented interfaces between the event platform, subledger and communication applications.

## Accessibility requirements

Number the main messages and include exact IDs in the message labels. Use an exception frame and explicit `Rejected or missing accounting message` text rather than colour alone. Minimum final sizes are 14 pt for participant labels and 12 pt for messages and notes. Accessibility text must identify the three catalogue gaps and describe the repair path.

## Source references

- `[IFRS-CONCEPTUAL-FRAMEWORK-2018]`
- `examples/horizon-bank/applications.md`, `interfaces.md`, `systems-of-record.md`, `accounting-events.md`, `reconciliations.md` and `controls.md`.

## Chapter placement and publication caption

Place after the responsibility table and explanatory paragraph in Chapter 32, section `Worked example: deposit interest posting`, and before `Why a full bank needs many application responsibilities`.

Publication caption: `Figure FIG-32-03. Deposit interest posting. It separates governed product terms, deposit balance, scheduled calculation, event transport, accounting, reconciliation and customer communication, and it marks catalogue gaps instead of inventing interfaces.`

## Review criteria

- Every governed ID and name matches its catalogue record; `HB-ACC-01` is not presented as an interface.
- The three pending interface points are visibly qualified and contain no fabricated `HB-INT-*` IDs.
- `HB-APP-076` is a transport platform, `HB-APP-058` is product accounting and `HB-APP-059` is legal-entity accounting.
- The rejected-message path requires owned repair and reconciliation before closure.
- At 4.5 inches wide, participants and messages remain at least 12 pt, no message label overlaps a lifeline, no note is clipped, and sequence order is unambiguous.
