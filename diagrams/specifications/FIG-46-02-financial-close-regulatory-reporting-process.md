# FIG-46-02: Financial close and regulatory reporting process

## Purpose

Show the controlled path from period cut-off through source completion, reconciliation, adjustment, consolidation, attestation, regulatory-report approval, submission and correction.

## Audience

Finance, reconciliation, regulatory reporting, data, audit and architecture stakeholders.

## Question answered

How are adjustments, reconciliations, consolidation, approval and submission controlled?

## Notation

Camunda-compatible BPMN 2.0 collaboration. Editable source: `diagrams/source/bpmn/FIG-46-02-financial-close-regulatory-reporting-process.bpmn`. Publication export: `diagrams/exported/svg/FIG-46-02-financial-close-regulatory-reporting-process.svg`.

## Required elements

- Scenario `HB-SCN-16 Close the Books and Submit a Regulatory Return`, value stream `HB-VS-09 Record, Reconcile and Report`, process `HB-PROC-05 Record, Reconcile and Report`.
- `Horizon Bank` pool and `HB-EXT-015 Prudential and Conduct Reporting Gateway` pool.
- Horizon Bank lanes `Product and subledger owners`, `General Ledger and close`, `Reconciliation and financial control`, `Regulatory data and reporting`, and `Approver or accountable executive`.
- Catching timer start event `Governed period cut-off`; none end events `Books closed and return acknowledged`, `Submission corrected and acknowledged`, and `Close or submission exception escalated`.
- Tasks: complete source populations; process accounting events; service task `Post balanced journal batches`; run reconciliations; investigate breaks; propose adjustments; obtain adjustment decision from the accountable finance role; confirm intercompany and consolidation; attest close; assemble regulatory dataset; validate lineage and adjustments; obtain submission authority from the accountable executive; service task `Submit regulatory return`; assess rejection or correction; version and resubmit.
- Parallel gateway pair `Collect close inputs` forks the independently prepared governed source populations and joins them before the completeness decision. No conditional flow leaves either parallel gateway.
- Exclusive gateways: `Source populations complete?` with `yes` and `no`; `Journal batch accepted?` with `yes` and `no`; `Material break unresolved?` with `yes` and `no`; `Adjustment required?` with `yes` and `no`; `Adjustment authorised by accountable finance role?` with `yes` and `no`; `Close exception authorised by accountable executive?` with `yes` and `no`; `Consolidation complete?` with `yes` and `no`; `Close attested?` with `yes` and `no`; `Dataset and lineage valid?` with `yes` and `no`; `Return authorised for submission?` with `yes` and `no`; and `Correction required?` with `yes` and `no`. Each is data-based and every outgoing sequence flow is labelled.
- Event-based gateway `Await submission response` follows `Submit regulatory return` and leads only to catching intermediate message events `Submission acknowledgement received` and `Submission rejection received`, or catching intermediate timer event `Submission-response period elapsed`; the timer duration remains governed outside the figure.
- Interrupting error boundary event `Reporting gateway unavailable` is attached to `Submit regulatory return` and routes to governed retry or `Close or submission exception escalated`. Interrupting error boundary event `Journal posting failed` is attached to `Post balanced journal batches` and routes to investigation before any retry.
- Interrupting message start event `Late source or correction notice received` starts an event subprocess contained in the Horizon Bank process while the close instance remains open. The event subprocess preserves the prior close and return, versions the affected data, repeats adjustment and submission authority, and ends only at corrected acknowledgement or owned escalation.
- Applications `HB-APP-058 Product Subledger Platform`, `HB-APP-059 General Ledger`, `HB-APP-060 Enterprise Reconciliation`, `HB-APP-082 Regulatory Data Platform`, `HB-APP-062 Regulatory Reporting`, `HB-APP-078 Managed File Transfer Platform`, `HB-APP-079 Enterprise Batch Scheduler`; interfaces `HB-INT-082 Subledger Journal Batch`, `HB-INT-083 General Ledger Reconciliation Feed`, `HB-INT-085 Scheduled Reconciliation Run`, `HB-INT-087 Regulatory Dataset Batch`, `HB-INT-088 Regulatory Return Submission`; controls `HB-CTRL-28 Accounting-Event Completeness and Mapping`, `HB-CTRL-29 Manual Journal and Adjustment Approval`, `HB-CTRL-30 Financial Close and Consolidation Attestation`, `HB-CTRL-32 Regulatory Reporting Lineage and Submission`; reconciliations `HB-REC-030 Subledger to General Ledger`, `HB-REC-031 General Ledger to Consolidation and Intercompany`, `HB-REC-033 Regulatory Report to Governed Source`, `HB-REC-036 Suspense and Unapplied Cash`.

## Required relationships

Sequence flows remain within the bank pool. `HB-INT-088` is the file exchange and acknowledgement message flow with the external gateway; the governed producer is `HB-APP-062` and technical consumer is `HB-APP-078 Managed File Transfer Platform` across `HB-EXT-015`. A receipt or acknowledgement proves transmission response, not correctness. Manual adjustment uses maker and approver separation and retains the original event or journal reference. Close requires explicit treatment of material unresolved breaks.

## Main flow or structure

Read left to right from cut-off through source completion, accounting, reconciliation, close and report submission. Use only the specified interrupting message event subprocess for a late source or correction notice, returning through governed adjustment, dataset version and resubmission rather than overwriting the earlier submission.

## Alternative and exception flows

Show incomplete source, rejected journal batch, close exception authorised by the accountable executive, adjustment lacking the accountable finance role's authority, intercompany difference, failed attestation, lineage or dataset defect, return rejection, the attached reporting-gateway failure, submission-response timeout and the specified correction event subprocess. No legal deadline, timer duration or return-specific rule may be invented.

## Scope

Scope is one legal-entity or group close and one material regulatory return.

## Exclusions

Exclude tax filing, chart of accounts, journal lines, country close calendar, report schema, regulatory deadline, applicability decision, quantitative recovery target, physical deployment and exact BIAN mappings.

## Accessibility requirements

Use standard BPMN symbols with named lanes, events, gateways and message flows. Every branch and exception event is text-labelled. External pool uses dashed context styling. Exception paths use solid red labelled sequence flows or solid red labelled borders. Minimum text size after placement is 12 pt on the spread.

## Source references

[OMG-BPMN], [IFRS-CONCEPTUAL-FRAMEWORK-2018], [BCBS-239], [BIAN-SERVICE-LANDSCAPE-14-PV45-48], Horizon Bank finance catalogues.

## Chapter placement and caption

Place immediately after the eight-step list under `## Worked trace: close the books and submit a return` and before the paragraph beginning `The scenario is not complete merely because a file left the bank.`

Publication caption: `Figure FIG-46-02. Financial close and regulatory reporting process. It shows how source completion, reconciliation, adjustments, consolidation, attestation, submission and correction are governed and why an acknowledgement alone does not complete the process.`

## Publication target

Two-page spread, 9.0 by 7.0 inches.

## Review criteria

- Exactly two pools and five Horizon Bank lanes are shown.
- All three end outcomes, five interfaces, four controls and four reconciliations are visible.
- No sequence flow crosses pools, and submission plus acknowledgement use message flows.
- At least ten alternative or exception paths are shown.
- The parallel gateway pair, all eleven exclusive gateways, the event-based gateway with its three catching events, both attached error boundary events and the interrupting message event subprocess use the specified BPMN types; no unlisted gateway is introduced.
- The correction path creates a new version and never overwrites the original close or return.
- No text is below 12 pt after placement on the spread and no legal deadline, return rule or BIAN equivalence is invented.
