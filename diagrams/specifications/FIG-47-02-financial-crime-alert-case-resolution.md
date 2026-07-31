# FIG-47-02: Financial-crime alert to case resolution

## Purpose

Show the formal process from a screening or transaction-monitoring alert through triage, investigation, controlled action, escalation or disclosure decision, case-to-source reconciliation and closure.

## Audience

Financial-crime operations, Compliance, sanctions, application, data, control and architecture stakeholders.

## Question answered

How do screening, monitoring, investigation, escalation and reporting collaborate without treating an alert as proof or inventing a jurisdiction-specific disclosure route?

## Notation

Camunda-compatible Business Process Model and Notation (BPMN) 2.0 collaboration with BPMN Diagram Interchange coordinates.

- Editable source: `diagrams/source/bpmn/FIG-47-02-financial-crime-alert-case-resolution.bpmn`
- Publication export: `diagrams/exported/svg/FIG-47-02-financial-crime-alert-case-resolution.svg`

## Required elements

- Scenario: `HB-SCN-17 Investigate a Financial-Crime Alert`.
- Applications: `HB-APP-018 Name and Sanctions Screening`; `HB-APP-065 Anti-Money Laundering Transaction Monitoring`; `HB-APP-067 Financial Crime Investigation Case Management`.
- Interfaces: `HB-INT-059 Screening Alert Event`, producer `HB-APP-018`, consumer `HB-APP-067`, external context `HB-EXT-012 Screening Data Connectivity`; `HB-INT-091 Financial Crime Alert Event`, producer `HB-APP-065`, consumer `HB-APP-067`.
- Control and evidence: `HB-CTRL-02 Transaction Screening and Referral`; `HB-CTRL-34 Transaction Monitoring and Investigation`; `HB-REC-035 Financial-Crime Case to Source Evidence`; `HB-SOR-20 Financial-Crime and Fraud Case Authority`.

- One expanded pool, `Horizon Bank`, with lanes `Screening and monitoring`, `Financial-crime operations`, and `Authorised compliance decision`.
- One collapsed external pool, `Applicable reporting authority (jurisdiction-specific)`. This participant has no invented Horizon Bank ID or interface.
- Message start events `Screening alert received (HB-INT-059)` and `Monitoring alert received (HB-INT-091)` feeding a converging exclusive gateway `Alert source`.
- User tasks `Prioritise and triage alert`, `Gather linked party, transaction and rule evidence`, `Investigate and document rationale`, `Perform authorised compliance decision`, and `Verify case-to-source trace (HB-REC-035)`.
- Service task `Create or link case in HB-APP-067`.
- Exclusive gateways `Case required?`, `Action or escalation required?`, `Disclosure applicable and authorised?`, and `Evidence complete?`, with every outgoing condition labelled.
- End events `Alert closed with governed rationale`, `Case closed with controlled action`, and `Exception: evidence incomplete`.
- Data objects `Originating alert and rule/model version`, `Source party and transaction references`, `Investigation evidence`, and `Disposition record`; data store `HB-SOR-20 Financial-Crime and Fraud Case Authority`.
- A message throw/catch exchange to the external pool labelled `Jurisdiction-specific disclosure, if applicable`; do not assign an `HB-INT-*` ID because the interface is not catalogued.
- A non-interrupting timer boundary event on investigation labelled `Review due date reached`, routing to escalation rather than silently closing the case.

## Required relationships

Sequence flow stays inside the Horizon Bank pool. Message flows alone cross to the external participant. Both alerts retain their original semantics and converge only after receipt.

## Main flow or structure

The two alert start events converge after receipt, create or link a case, gather evidence, investigate, make an authorised decision, verify the case-to-source trace and reach a governed closure end state.

## Alternative and exception flows

A `No case` branch records a triage rationale and continues to reconciliation before closure. An action branch records the authorised restriction, customer-review or escalation decision. A disclosure branch exists only after the authorised decision and must not expose its state to unauthorised lanes. Failed evidence verification loops back to evidence gathering; expiry routes to an explicit exception end event.

## Scope

Scope is alert triage and investigation.

## Exclusions

Exclude fraud-loss processing, card-dispute workflow, detailed detection logic, legal deadlines, named regulators, disclosure formats, customer communication text and any claim of legal compliance. `HB-INT-091` must not be shown with `HB-APP-066` as producer; the catalogue producer is only `HB-APP-065`.

## Accessibility requirements

Use formal BPMN symbols plus text labels. Lanes, gateways and end states must not rely on colour. Main flow reads left to right; exception flows use an explicit `Exception` label and heavy border. Element labels are at least 14 pt and annotations at least 12 pt at publication size.

## Source references

- `[FATF-RECOMMENDATIONS-2025-PV47]`
- `[BCBS-OPERATIONAL-RESILIENCE-2021]`
- `research/bpmn/omg-bpmn-2.0.2.md`
- `examples/horizon-bank/scenario-catalogue.md`
- `examples/horizon-bank/interfaces.md`
- `examples/horizon-bank/controls.md`
- `examples/horizon-bank/reconciliations.md`

## Chapter placement and publication caption

Place immediately after the numbered trace in `## Worked trace: investigate a financial-crime alert`, before `## Security, privacy and resilience`.

`Figure FIG-47-02. BPMN collaboration from financial-crime alert to governed case resolution. Screening and monitoring alerts retain their source meaning, investigation preserves evidence and authority, and any external disclosure remains jurisdiction-specific rather than an invented catalogue interface.`

## Page target

Single-page portrait, maximum live area 4.5 by 7.0 inches.

## Review criteria

- Both start events, four exclusive gateways, five user tasks, one service task, three end events, timer boundary event, four data objects and `HB-SOR-20` are present.
- `HB-INT-059` and `HB-INT-091` show their exact producers and consumer.
- No sequence flow crosses a pool; the reporting-authority exchange is a message flow.
- Every gateway branch is labelled, and the incomplete-evidence loop returns to evidence gathering.
- No alert is labelled confirmed wrongdoing, and no reporting deadline or regulator is invented.
- No clipping, overlap or unreadable gateway labels; maximum four line crossings, none through a task or gateway.
