# FIG-46-01: Finance and accounting event architecture

## Purpose

Show how governed operational occurrences become accounting events, product-subledger entries, General Ledger balances, reconciliation evidence and reporting datasets.

## Audience

Finance, product, data, reconciliation, reporting, audit and architecture stakeholders.

## Question answered

How do operational events reach subledgers, the General Ledger, reconciliation and reporting?

## Notation

PlantUML event-architecture view using the Part V shared style. Editable source: `diagrams/source/plantuml/FIG-46-01-finance-accounting-event-architecture.puml`. Publication export: `diagrams/exported/svg/FIG-46-01-finance-accounting-event-architecture.svg`.

## Required elements

- Panel A, `Eight-stage accounting backbone`, contains exactly these numbered stages. The left page contains `1 Business occurrence`, `2 Governed accounting event`, `3 HB-APP-058 Product Subledger Platform`, and `4 HB-APP-059 General Ledger`. The right page contains `5 HB-APP-060 Enterprise Reconciliation`, `6 HB-APP-082 Regulatory Data Platform`, `7 HB-APP-062 Regulatory Reporting`, and `8 HB-APP-063 Management Reporting and Performance`.
- The inner edge of left-page Panel A ends with marker `A1 continues: Stage 4 General Ledger to Stage 5 Enterprise Reconciliation`. The inner edge of right-page Panel A begins with matching marker `A1 continued from: Stage 4 General Ledger to Stage 5 Enterprise Reconciliation`. A connector reaches each local marker, but no physical connector crosses the gutter.
- The figure uses exactly seven selected interfaces. Panel A shows `HB-INT-082 Subledger Journal Batch`, `HB-INT-083 General Ledger Reconciliation Feed`, `HB-INT-087 Regulatory Dataset Batch`, `HB-INT-088 Regulatory Return Submission`, and `HB-INT-089 Management Reporting Dataset`. Panel B shows the representative event inputs `HB-INT-040 Loan Accounting Message` and `HB-INT-081 Treasury Accounting Event`.
- Panel B, `Representative event traces`, contains exactly three examples: `HB-APP-020 Deposit Account Processing` with `HB-ACC-05 Deposit Principal Received`; `HB-APP-027 Loan and Facility Servicing` with `HB-ACC-02 Loan Principal Advanced` over `HB-INT-040`; and `HB-APP-054 Treasury Trading and Position Management` with `HB-ACC-24 Treasury Trade Settled` over `HB-INT-081`.
- Panel C, `Governance and evidence`, groups authorities `HB-SOR-04 General Ledger Authority` and `HB-SOR-24 Regulatory Return Authority`; controls `HB-CTRL-28 Accounting-Event Completeness and Mapping`, `HB-CTRL-29 Manual Journal and Adjustment Approval`, `HB-CTRL-30 Financial Close and Consolidation Attestation`, and `HB-CTRL-32 Regulatory Reporting Lineage and Submission`; and reconciliations `HB-REC-030 Subledger to General Ledger`, `HB-REC-031 General Ledger to Consolidation and Intercompany`, `HB-REC-033 Regulatory Report to Governed Source`, `HB-REC-034 Management Report to Finance and Risk Sources`, and `HB-REC-036 Suspense and Unapplied Cash`.
- Panel D, `Exceptions and catalogue boundary`, contains exactly five grouped callouts: `Ingress`, `Mapping and posting`, `Close and reconciliation`, `Reporting`, and `Correction and resubmission`. It also contains the note `Representative selection only. See examples/horizon-bank/accounting-events.md, interfaces.md, controls.md and reconciliations.md for governed catalogue detail omitted from this figure.`

## Required relationships

Panel A uses labelled relationships `records occurrence`, `maps under effective rule`, `posts balanced journal batch` over `HB-INT-082`, `compares defined populations` over `HB-INT-083`, and `curates attested dataset`. The Stage 4 flow stops at the left-page `A1 continues` marker; the right-page flow starts at the matching `A1 continued from` marker and enters Stage 5. Stage 6 sends `HB-INT-087` to Stage 7 and `HB-INT-089` to Stage 8; Stage 7 sends `HB-INT-088` to a compact external reporting-gateway stub. Panel B traces terminate at Stage 2, then share the backbone. `HB-SOR-04` is attached locally to Stage 4 on the left page and `HB-SOR-24` locally to Stage 7 on the right page. Product applications never send uncontrolled debit or credit lines to Stage 4. Stage 5 identifies and manages breaks but has no write relationship to source, subledger or ledger authorities. Reporting datasets retain lineage to governed sources authorised by accountable data owners.

## Main flow or structure

Use an explicit four-panel two-page composition, with coordinates measured independently on each 4.5 by 7.0 inch page. Panel A occupies `x 0.25-4.25, y 0.25-2.85` on both pages. Stages 1-4 run left to right on the left page; Stages 5-8 run left to right on the right page, with Stages 7 and 8 branching from Stage 6. The paired `A1 continues` and `A1 continued from` markers sit at the respective inner margins. Panel B occupies `x 0.25-4.25, y 3.05-6.75` on the left page and stacks the three representative traces. Panel C occupies `x 0.25-4.25, y 3.05-5.05` on the right page and groups authorities, controls and reconciliations without reproducing their descriptions. Panel D occupies `x 0.25-4.25, y 5.20-6.75` on the right page and uses two columns for the five exception groups plus the omitted-detail note. The four panel regions do not overlap, remain at least 0.15 inches apart, and do not obstruct the backbone. Keep the centre gutter empty and use at most three text lines in any stage box.

## Alternative and exception flows

Panel D groups exceptions deterministically: `Ingress` covers missing or duplicate events; `Mapping and posting` covers unmapped events, rejected subledger entries and unbalanced or rejected journal batches; `Close and reconciliation` covers closed-period adjustment under `HB-CTRL-29`, reconciliation breaks and suspense decisions under `HB-ACC-30`; `Reporting` covers lineage defects, reporting adjustments and return rejection; `Correction and resubmission` preserves the original event and dataset version before a new submission. Each group uses a solid red labelled border and names its affected stage numbers in text. Any solid red leader remains entirely on the right page; no exception leader or other connector crosses the gutter.

## Scope

Scope is the eight-stage logical accounting-event and reporting pattern, three representative event traces, and grouped governance, evidence and exception callouts.

## Exclusions

Exclude all catalogue records not named in the selected panels, full event inventory, accounting policy, chart of accounts, debit and credit prescriptions, tax calculation, return schema, jurisdiction applicability, transport protocol, physical deployment and exact BIAN mappings. The Panel D catalogue note directs readers to the omitted governed detail.

## Accessibility requirements

Panels have numbered headings and distinct solid borders. Stages use both semantic stereotypes and shape cues. Authorities are explicitly labelled. Exceptions use solid red labelled borders and solid red labelled connectors; dashed styling is reserved for asynchronous or dependency relationships. The backbone remains readable in greyscale. Minimum text size after placement is 12 pt on the spread.

## Source references

[IFRS-CONCEPTUAL-FRAMEWORK-2018], [IFRS-IAS-12-INCOME-TAXES], [BCBS-239], [BIAN-SERVICE-LANDSCAPE-14-PV45-48], Horizon Bank finance catalogues.

## Chapter placement and caption

Place immediately after the introductory paragraphs under `## Follow the accounting chain` and the `### Accounting event` explanation, before `### Simplified accounting examples`.

Publication caption: `Figure FIG-46-01. Finance and accounting event architecture. The eight-stage backbone is illustrated with three representative event traces and grouped governance, reconciliation and exception callouts; the governed catalogues retain the omitted detail.`

## Publication target

Two-page spread, 9.0 by 7.0 inches.

## Review criteria

- Exactly four named panels are present. Panel A contains Stages 1-4 exactly once on the left page and Stages 5-8 exactly once on the right page.
- The left inner margin shows exactly `A1 continues: Stage 4 General Ledger to Stage 5 Enterprise Reconciliation`; the right inner margin shows exactly `A1 continued from: Stage 4 General Ledger to Stage 5 Enterprise Reconciliation`.
- Panel A shows the five backbone interfaces `HB-INT-082`, `HB-INT-083`, `HB-INT-087`, `HB-INT-088` and `HB-INT-089`; Panel B adds only `HB-INT-040` and `HB-INT-081`.
- Panel B contains exactly the three selected event traces named in this specification, not a full event inventory.
- Panel C contains exactly two authorities, four controls and five reconciliations; `HB-SOR-04` and `HB-SOR-24` attach only to their specified stages.
- Panel D contains exactly five grouped exception callouts and the four-file omitted-catalogue note. Corrections retain the original event reference and version.
- Panel B occupies only the specified left-page lower region. Panels C and D occupy only their specified right-page lower regions. The four panel regions do not overlap or obstruct Panel A.
- No source application has a direct journal arrow to `HB-APP-059`, and reconciliation has no write relationship to an authoritative source.
- Reporting views are labelled derived or attested for purpose, not source-transaction authorities.
- The Stage 4 connector terminates at the local `A1 continues` marker and the Stage 5 connector starts at the local `A1 continued from` marker; no physical connector, leader or panel border crosses the centre gutter.
- No clipping, overlap, text below 12 pt after placement, journal prescription, jurisdiction claim or BIAN equivalence appears.
