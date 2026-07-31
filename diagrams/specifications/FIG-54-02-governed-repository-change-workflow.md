# FIG-54-02: Governed repository change workflow

## Purpose

Define a formal workflow from architecture-change proposal through impact evidence, concern review, authorised decision, implementation verification, publication and later review.

## Audience

Architecture repository owners, business and technical reviewers, decision owners, assurance functions and delivery teams.

## Question answered

How does an architecture change move from proposal to evidence, decision, publication and review?

## Notation

Camunda-compatible BPMN 2.0 collaboration with BPMN Diagram Interchange coordinates.

- Editable source: `diagrams/source/bpmn/FIG-54-02-governed-repository-change-workflow.bpmn`
- Publication export: `diagrams/exported/svg/FIG-54-02-governed-repository-change-workflow.svg`

## Required elements

- Expanded pool `Horizon Bank architecture governance` with lanes `Proposer`, `Repository steward`, `Concern reviewers`, `Authorised decision owner`, and `Delivery and verification`.
- Collapsed pool `Version-control repository`, treated as a technical participant rather than an approver.
- Message start event `Architecture change proposed`.
- User tasks `State decision, reason, scope and affected IDs`, `Analyse inbound and outbound impacts`, `Gather evidence and alternatives`, `Review relevant concerns`, `Resolve findings`, `Make authorised decision`, `Implement accepted change`, `Verify implementation against decision`, `Publish governed records and views`, and `Perform event-driven or scheduled review`.
- Service tasks `Validate schema, IDs, controlled values and references` and `Run publication checks`.
- Exclusive gateways `Structural validation passed?`, `Review findings resolved?`, `Decision`, `Implementation conforms?`, and `Later evidence contradicts assumption?`.
- End events `Rejected`, `Revision required`, `Published and monitored`, and `Superseded or reopened`.
- Timer catch event `Scheduled review date`; signal catch events `Product, interface, incident, cutover, retirement or BIAN release event` converging on later review.
- Data objects `Change proposal`, `Impact trace`, `Evidence and alternatives`, `Review findings`, `Architecture decision record`, `authorised exception`, and `Verification evidence`; data store `Governed architecture repository`.

## Required controlled example

Use a note for change to `HB-APP-034 Payment Orchestration` affecting `HB-INT-036 Accepted Payment Command`, `HB-CTRL-15 Payment Duplicate and Idempotency Control`, `HB-SOR-08 Payment Instruction and Processing Authority`, `HB-CRIT-02 Make a Time-Critical Payment`, `HB-TECH-009 Payments Processing Classification`, `HB-SCN-02` and `HB-SCN-09`. A related update to `HB-BIAN-02` cannot change `Pending / Unverified` without separate versioned BIAN evidence and mapping review.

## Required relationships

Structural validation failure returns to the proposer. Relevant concern review is selected by impact, not performed ceremonially by every lane. Decision outcomes are `Approve`, `Approve with bounded exception`, `Reject`, and `Revision required`. Version-control merge occurs only after authorised decision and verification; a message acknowledgement from the repository is not governance approval. Contradictory later evidence reopens or supersedes the record.

Sequence flow remains inside the governance pool. Exchanges with version control use message flow. Automation may validate and publish but cannot perform the user task `Make authorised decision`.

## Main flow or structure

`Architecture change proposed` leads to `State decision, reason, scope and affected IDs`, `Analyse inbound and outbound impacts`, and `Gather evidence and alternatives`. `Validate schema, IDs, controlled values and references` then tests `Structural validation passed?`; `Yes` selects the concern reviewers implied by the impact trace, performs `Review relevant concerns`, resolves findings, and tests `Review findings resolved?`. The `Decision` gateway follows the human task `Make authorised decision`. `Approve` or `Approve with bounded exception` permits `Implement accepted change`, then `Verify implementation against decision`; only `Implementation conforms? = Yes` permits version-control exchange, `Run publication checks`, and `Publish governed records and views`. `Published and monitored` waits for `Scheduled review date` or `Product, interface, incident, cutover, retirement or BIAN release event`, then `Perform event-driven or scheduled review`. `Later evidence contradicts assumption? = No` returns to monitoring; `Yes` terminates at `Superseded or reopened` and creates a new governed proposal.

## Alternative and exception flows

`Structural validation passed? = No` returns the proposal to `State decision, reason, scope and affected IDs`. Unresolved concern findings return to `Resolve findings` and re-review. `Decision = Reject` ends `Rejected`; `Decision = Revision required` ends `Revision required`; `Approve with bounded exception` must attach scope, decision owner, compensating control and review or expiry condition before implementation. `Implementation conforms? = No` returns to `Implement accepted change` and blocks merge and publication. Failed publication checks return to repair and fresh verification. A proposed change to `HB-BIAN-02` without separate versioned BIAN evidence retains `Pending / Unverified` and returns to mapping assessment rather than publishing a status promotion.

## Scope

Scope is architecture record change.

## Exclusions

Exclude code-delivery workflow, named tools, commit commands, universal review forums, automatic approval, and a final conformance vocabulary not yet governed in the repository.

## Accessibility requirements

Every decision outcome and end state is text-labelled. Human and automated tasks use formal BPMN task markers and labels. Exception and reopen paths are explicit, not colour-only. Minimum text sizes are 14 pt and 12 pt.

## Source references

- `[BCBS-CORPORATE-GOVERNANCE-2015]`
- `[BCBS-OP-RISK-2021]`
- `research/bpmn/omg-bpmn-2.0.2.md`
- `examples/horizon-bank/organisation-and-roles.md`
- `examples/horizon-bank/controlled-vocabularies.md`
- `examples/horizon-bank/bian-mapping-register.md`

## Chapter placement and publication caption

Place after `### 6. Publish and monitor` in `## Operate a controlled change workflow`, before `## Define conformance without pretending all differences are equal`.

`Figure FIG-54-02. BPMN workflow for governed architecture-repository change. Automation validates structure and publication, while accountable people review meaning and decide; a version-control merge records the accepted change but is not itself approval.`

## Page target

Two-page landscape spread, maximum live area 10.0 by 7.0 inches, with no critical content in the central 0.5-inch gutter band.

## Review criteria

- Five lanes, one external pool, ten user tasks, two service tasks, five gateways, four end events, one timer event, signal events, seven data objects and one data store appear.
- Automation never reaches approval without `Make authorised decision`.
- All four decision outcomes are visible and labelled.
- The `HB-APP-034` impact set is exact and `HB-BIAN-02` remains `Pending / Unverified` unless separate evidence path is completed.
- No sequence flow crosses a pool; version control uses message flow.
- No clipping or overlap; no critical decision or label falls in the gutter.
