# FIG-53-01: Legacy-modernisation transition roadmap

## Purpose

Show how payment coordination responsibilities move through current, coexistence and target states while data authority, controls, reconciliation, operations and temporary exit conditions remain explicit.

## Audience

Transformation leaders, business owners, payments, data, finance, risk, operations and enterprise architects.

## Question answered

How can responsibilities move through coexistence without losing control, authority or traceability?

## Notation

Original Draw.io roadmap with three architecture-state columns and horizontal concern lanes.

- Editable source: `diagrams/source/drawio/FIG-53-01-legacy-modernisation-transition-roadmap.drawio`
- Publication export: `diagrams/exported/svg/FIG-53-01-legacy-modernisation-transition-roadmap.svg`

## Required elements

- Critical outcome and scope: `HB-CRIT-02 Make a Time-Critical Payment`; initial work package scoped to `HB-SCN-09 Execute an Immediate Domestic Payment`.
- Current applications: `HB-APP-033 Payment Initiation Service`; `HB-APP-035 Payment Routing and Clearing`; `HB-APP-036 Settlement and Nostro Management`.
- Target addition: `HB-APP-034 Payment Orchestration`, explicitly `Target / Proposed`.
- Interfaces: `HB-INT-023 Retail Payment Initiation`; `HB-INT-036 Accepted Payment Command`; `HB-INT-064 Immediate Payment Exchange`.
- Authority and finance: `HB-SOR-08 Payment Instruction and Processing Authority`; `HB-ACC-14 Payment Settlement Recognised`.
- Controls and evidence: `HB-CTRL-14 Payment Instruction, Entitlement and Funds Validation`; `HB-CTRL-15 Payment Duplicate and Idempotency Control`; `HB-REC-012 Payment Instruction to Processing Status`; `HB-REC-013 Payment Clearing Submission and Response`; `HB-REC-014 Settlement Account and Payment Ledger`; `HB-TECH-009 Payments Processing Classification`.

## Required relationships

Columns: `Current`, `Transition: controlled coexistence`, `Target responsibility allocation`. Lanes: customer outcome and population; application responsibility; interaction and routing; authoritative state; accounting and reconciliation; controls; operations and ownership; temporary elements and exit criteria.

The transition column must state: selected immediate-payment population uses `HB-APP-034`; other authorised populations retain current routing; `HB-APP-033` -> `HB-APP-034` uses `HB-INT-036`; one writer of record is named for each population under `HB-SOR-08`; both paths create controlled accounting evidence and run the applicable reconciliations; joint runbooks and rollback or forward-recovery rules operate until acceptance gates pass.

The target column must not claim every payment type uses `HB-APP-034`; use `authorised responsibility set`. Every temporary bridge, routing rule, correlation store and manual control has an owner and an explicit retirement condition.

## Main flow or structure

Read each lane from `Current` through `Transition: controlled coexistence` to `Target responsibility allocation`. In `Current`, the authorised current payment path owns routing and the applicable `HB-SOR-08` population. Entry to transition first defines the selected immediate-payment population, writer of record and exit criteria. `HB-APP-033 Payment Initiation Service` then sends `HB-INT-036 Accepted Payment Command` to `HB-APP-034 Payment Orchestration` for that population, while other authorised populations retain current routing. Both routes create accounting evidence and are tested by `HB-REC-012`, `HB-REC-013` and `HB-REC-014` under `HB-CTRL-14`, `HB-CTRL-15` and `HB-TECH-009`. Passing the acceptance gates transfers the authorised responsibility set to the target allocation; each temporary bridge, routing rule, correlation store and manual control then reaches its named `Exit when...` retirement condition. The target terminates at `Authorised responsibility allocation operating with reconciled evidence`, without claiming that every payment type moved.

## Alternative and exception flows

Show `Shadow observation`, `Population split`, `Failed acceptance gate`, `Rollback where reversible`, and `Forward recovery where external business effect already occurred`. A failed reconciliation stops authority transfer. In-flight and unknown outcomes go to controlled investigation, not bulk replay.

## Scope

Scope is a responsibility roadmap, not a delivery schedule.

## Exclusions

Exclude dates, percentages, transaction volumes, budgets, staffing, physical products, country finality rules, numerical recovery objectives and any claim that `HB-BIAN-02` selects a target service boundary.

## Accessibility requirements

Architecture states are written in every column header and use distinct border patterns. Each move has a verb and direction. Temporary elements carry `Temporary` and `Exit when...` text. Minimum text sizes are 14 pt and 12 pt; colour is redundant.

## Source references

- `[BCBS-OP-RISK-2021]`
- `[BCBS-OPERATIONAL-RESILIENCE-2021]`
- `[BIAN-SERVICE-LANDSCAPE-14]`
- `examples/horizon-bank/applications.md`
- `examples/horizon-bank/interfaces.md`
- `examples/horizon-bank/reconciliations.md`

## Chapter placement and publication caption

Place after the current-transition-target comparison table in `## Describe three architecture states explicitly`, before `## Select a modernisation strategy by responsibility`.

`Figure FIG-53-01. Payment-responsibility transition roadmap for Horizon Bank. Selected populations move through controlled coexistence with one authority, reconciled outcomes and temporary exit conditions; the figure is a responsibility roadmap, not a dated delivery commitment.`

## Page target

Two-page landscape spread, maximum live area 10.0 by 7.0 inches, with no critical content in the central 0.5-inch gutter band.

## Review criteria

- All three state columns and eight concern lanes appear.
- All required IDs and names are exact; `HB-INT-036` direction is `HB-APP-033` to `HB-APP-034`.
- Each transition population has exactly one stated authority and each temporary element has an owner and exit condition.
- Failed reconciliation visibly blocks authority transfer.
- No dates, percentages, volumes, budgets or quantitative recovery targets appear.
- Maximum six connector crossings; none crosses the gutter or obscures a state boundary.
