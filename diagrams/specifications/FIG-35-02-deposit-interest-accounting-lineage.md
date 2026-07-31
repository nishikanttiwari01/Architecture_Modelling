# FIG-35-02: Deposit-interest accounting lineage

## Purpose

Trace a deposit-interest calculation from governed product terms and deposit balance through accounting, reconciliation and customer reporting while retaining authority, provenance and known interface gaps.

## Audience

Data, finance, accounting, audit and application stakeholders.

## Question answered

How does an operational calculation become an accounting and reporting fact?

## Notation

- Notation: original PlantUML lineage view.
- Editable source: `diagrams/source/plantuml/FIG-35-02-deposit-interest-accounting-lineage.puml`.
- Publication export: `diagrams/exported/svg/FIG-35-02-deposit-interest-accounting-lineage.svg`.
- Layout target: single page, maximum live area 4.5 inches wide by 7.0 inches high.

## Required elements

- `HB-SOR-05 Product Definition and Price Authority`, supported by `HB-APP-013 Enterprise Product Catalogue` and `HB-APP-014 Pricing and Fee Management`.
- `HB-SOR-02 Deposit Account Authority`, supported by `HB-APP-020 Deposit Account Processing`.
- `HB-APP-021 Interest and Fee Accrual`, `HB-APP-076 Enterprise Event Streaming Platform`, `HB-APP-058 Product Subledger Platform`, `HB-APP-059 General Ledger`, `HB-APP-060 Enterprise Reconciliation` and `HB-APP-022 Statement and Correspondence Management`.
- `HB-INT-019 Deposit Price Retrieval`, `HB-INT-028 Deposit Accrual Event` and `HB-INT-082 Subledger Journal Batch`.
- `HB-ACC-01 Deposit Interest Accrued`.
- `HB-REC-004 Deposit Interest Accrual`, `HB-REC-030 Subledger to General Ledger` and `HB-REC-006 Customer Statement Completeness`.
- `HB-CTRL-09 Deposit Interest and Fee Calculation`, `HB-CTRL-28 Accounting-Event Completeness and Mapping` and `HB-CTRL-43 Customer Statement and Communication Completeness`.

## Required relationships

- Governed product and price records `supply authorised terms through` `HB-INT-019` to the deposit processor.
- `HB-APP-020` `supplies balance and agreement context to` `HB-APP-021` through an explicitly labelled `interface record pending` link.
- `HB-APP-021` `calculates under` `HB-CTRL-09` and `emits` `HB-INT-028` to `HB-APP-076`.
- `HB-ACC-01` is `the recognised accounting consequence of` the governed accrual result, not the technical event transport.
- The event consumer between `HB-APP-076` and `HB-APP-058` is labelled `pending in interface catalogue`.
- `HB-APP-058` `posts balanced product journals through` `HB-INT-082` to `HB-APP-059`, under `HB-CTRL-28`.
- `HB-APP-060` `performs` the three listed reconciliations and returns correction to the applicable calculation, subledger, ledger or communication owner.
- `HB-APP-022` `communicates the posted outcome`, under `HB-CTRL-43`; its upstream trigger is a labelled catalogue gap.
- Every transformation records `source version`, `effective time`, `processing time`, `rule version` and `approval or adjustment` as lineage attributes, without invented values.

## Main flow or structure

Use a left-to-right lineage with five labelled stages: `Governed terms and balance`, `Calculation`, `Transport and accounting consequence`, `Subledger and general ledger`, and `Reconciliation and customer reporting`. Place authority and control records above the main path and reconciliation below it.

## Alternative and exception flows

Show a rejected or missing event/journal branch, a late adjustment branch and a reconciliation-break branch. Each retains the original and corrected lineage, assigns repair to the responsible source owner and requires reconciliation before closure. Do not invent case or repair interface IDs.

## Scope

Conceptual lineage for one deposit-interest accounting consequence.

## Exclusions

- Interest formula, rate, amount, chart-of-accounts mapping, journal values or accounting-policy conclusion.
- Physical event schema, table design, retention period or quantitative control threshold.
- Invented interfaces from the event platform to the subledger or to customer communication.

## Accessibility requirements

Every stage and connector is text-labelled. Use solid lines for governed flows, dotted lines for provenance and dashed lines for catalogue gaps, with a legend. Exception branches use text and border treatment as well as colour. Minimum final sizes are 14 pt for stage and record labels and 12 pt for lineage attributes and connectors.

## Source references

- `[W3C-PROV-DM-2013]`
- `[IFRS-CONCEPTUAL-FRAMEWORK-2018]`
- `examples/horizon-bank/systems-of-record.md`, `applications.md`, `interfaces.md`, `accounting-events.md`, `reconciliations.md` and `controls.md`.

## Chapter placement and publication caption

Place after the final paragraph in Chapter 35, section `Worked lineage: deposit interest`, and before `Worked lineage: cross-border payment`.

Publication caption: `Figure FIG-35-02. Deposit-interest accounting lineage. It traces governed terms and balances into an accrual result, accounting consequence, subledger, general ledger, reconciliation and customer communication while preserving provenance and visible catalogue gaps.`

## Review criteria

- Every listed ID and name matches its catalogue; `HB-INT-028` and `HB-ACC-01` remain distinct artefacts.
- All three known interface gaps are explicitly labelled and have no fabricated IDs.
- Authority, calculation, transport, accounting, reconciliation and communication are visibly separate.
- Late adjustment and repair preserve the original lineage rather than overwrite history.
- At 4.5 inches wide, all text remains at least 12 pt, no connector label overlaps a node, gap and provenance line patterns are distinguishable, and there are no more than two connector crossings.
