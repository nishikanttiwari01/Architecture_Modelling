# FIG-53-02: Data-migration and cutover control flow

## Purpose

Define the formal control flow for migration population definition, extraction, transformation, reconciliation, approval, cutover, rollback or forward recovery and decommissioning.

## Audience

Data, delivery, payments, finance, operations, risk, control and architecture stakeholders.

## Question answered

How are extract, transform, reconcile, approve, cut over, roll back and decommission governed?

## Notation

Camunda-compatible BPMN 2.0 process with BPMN Diagram Interchange coordinates.

- Editable source: `diagrams/source/bpmn/FIG-53-02-data-migration-cutover-control-flow.bpmn`
- Publication export: `diagrams/exported/svg/FIG-53-02-data-migration-cutover-control-flow.svg`

## Required elements

- One expanded pool `Horizon Bank migration and cutover` with lanes `Business and data ownership`, `Migration delivery`, `Finance and control`, and `Operations and decision authority`.
- Message start event `authorised migration work package received`.
- User tasks `Define population and exclusions`, `Assign authority before, during and after`, `Approve transformation and defaulting rules`, `Review reconciliation breaks`, `Authorise cutover`, `Decide rollback or forward recovery`, and `Approve decommissioning`.
- Service tasks `Extract controlled snapshot`, `Transform with lineage`, `Load rehearsal target`, `Run technical controls`, `Run business reconciliations`, `Switch governed population route`, `Monitor cutover outcomes`, and `Revoke old access, jobs and routes`.
- Exclusive gateways `Population and authority authorised?`, `Technical controls pass?`, `Business reconciliations pass?`, `Cutover ready?`, `Material issue after cutover?`, `Business effect reversible?`, and `Decommissioning evidence complete?`.
- Intermediate timer event `Cutover window opens` and interrupting timer boundary event `Cutover window expires` on `Switch governed population route`.
- Error boundary events `Extraction or load failure` and `Route switch failure`, both leading to controlled stop and evidence preservation.
- End events `Rehearsal rejected`, `Cutover completed and reconciled`, `Rolled back and reconciled`, `Forward recovery completed`, and `Decommissioning deferred`.
- Data objects `Population definition`, `Authority matrix`, `Mapping and lineage`, `Counts, totals and checksums`, `Break register`, `Cutover decision`, and `Decommissioning evidence`.
- Data stores `HB-SOR-08 Payment Instruction and Processing Authority` and `Migration evidence store (transition-owned, not a new business authority)`.

## Required controlled checks

For the payment example, show `HB-REC-012 Payment Instruction to Processing Status` and `HB-REC-014 Settlement Account and Payment Ledger` as separate business reconciliations. `HB-CTRL-15 Payment Duplicate and Idempotency Control` applies during coexistence and cutover. `HB-ACC-14 Payment Settlement Recognised` is an example financial effect that cannot be erased by technical rollback.

## Required relationships

No cutover path is available until population, authority, technical controls and business reconciliations pass. A material post-cutover issue asks whether completed business effects are reversible. `Yes` permits controlled rollback with reconciliation; `No` requires forward recovery and investigation. Decommissioning is a later subprocess and can be deferred without undoing a successful cutover.

Sequence flow remains inside the pool. External-system interactions, if shown, use collapsed pools and message flows only. No dual-write path may omit a named writer of record, idempotency rule and stopping condition.

## Main flow or structure

`authorised migration work package received` leads to `Define population and exclusions`, `Assign authority before, during and after`, and gateway `Population and authority authorised?`. `Yes` proceeds through `Approve transformation and defaulting rules`, `Extract controlled snapshot`, `Transform with lineage`, `Load rehearsal target`, `Run technical controls` and gateway `Technical controls pass?`. Passing technical controls starts `Run business reconciliations`, including separate `HB-REC-012` and `HB-REC-014`, followed by `Review reconciliation breaks` and gateway `Business reconciliations pass?`. When `Cutover ready?` is `Yes`, wait for `Cutover window opens`, perform `Switch governed population route`, then `Monitor cutover outcomes`. `Material issue after cutover? = No` ends at `Cutover completed and reconciled`; decommissioning later checks `Decommissioning evidence complete?`, revokes old access, jobs and routes, and reaches the decommissioning approval outcome.

## Alternative and exception flows

`Population and authority authorised? = No`, failed technical controls, or failed business reconciliations return to the owning definition, transformation or break-resolution task and can terminate at `Rehearsal rejected`; none reaches cutover. `Extraction or load failure` preserves evidence and ends in controlled stop. `Cutover window expires` or `Route switch failure` stops switching and preserves the pre-cutover authority. If `Material issue after cutover? = Yes`, `Decide rollback or forward recovery` tests `Business effect reversible?`: `Yes` performs controlled rollback, reruns `HB-REC-012` and `HB-REC-014`, then ends `Rolled back and reconciled`; `No`, including an irreversible `HB-ACC-14 Payment Settlement Recognised` effect, performs investigation and forward repair before ending `Forward recovery completed`. If `Decommissioning evidence complete? = No`, terminate `Decommissioning deferred` while leaving the reconciled cutover intact.

## Scope

Scope is migration control.

## Exclusions

Exclude SQL, field mapping detail, product tools, dates, record counts, tolerance values, country rules and automatic approval. Row counts are technical evidence, not proof of balance or lifecycle integrity.

## Accessibility requirements

Every gateway branch is labelled and each end state is explicit. Rehearsal, cutover, rollback, forward recovery and decommissioning use text and distinct BPMN boundaries, not colour alone. Minimum text sizes are 14 pt and 12 pt.

## Source references

- `[BCBS-OP-RISK-2021]`
- `[BCBS-OPERATIONAL-RESILIENCE-2021]`
- `research/bpmn/omg-bpmn-2.0.2.md`
- `examples/horizon-bank/systems-of-record.md`
- `examples/horizon-bank/reconciliations.md`
- `examples/horizon-bank/controls.md`

## Chapter placement and publication caption

Place after the rehearsal list in `## Prepare cutover, rollback and recovery together`, before `## Decommission the old responsibility, not only the server`.

`Figure FIG-53-02. BPMN control flow for data migration and cutover. Population, authority, technical checks and business reconciliation gate cutover; a material issue leads to rollback only when business effects are reversible, otherwise to governed forward recovery.`

## Page target

Two-page landscape spread, maximum live area 10.0 by 7.0 inches, with no critical content in the central 0.5-inch gutter band.

## Review criteria

- Four lanes, seven user tasks, eight service tasks, seven gateways, two timer events, two error boundary events, five end events, seven data objects and two data stores appear.
- Cutover is unreachable until both technical controls and both named reconciliations pass.
- The irreversible-business-effect branch reaches forward recovery, never automatic rollback.
- No sequence flow crosses a pool and all gateway exits are labelled.
- No quantitative tolerance, record count or date is invented.
- No clipping or overlap; no critical gateway, end state or label falls in the gutter.
