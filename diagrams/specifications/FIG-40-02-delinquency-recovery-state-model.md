# FIG-40-02: Delinquency to recovery state model

## Purpose

Define a reviewable Horizon Bank author-model state path from a repayment warning through arrears, treatment, restructuring or recovery and final operational closure.

## Audience

Credit-risk, collections, recovery, finance, legal and architecture stakeholders.

## Question answered

How does an exposure move through arrears, restructuring, collection, recovery and closure?

## Notation

PlantUML state machine using the Part V shared style. Editable source: `diagrams/source/plantuml/FIG-40-02-delinquency-recovery-state-model.puml`. Publication export: `diagrams/exported/svg/FIG-40-02-delinquency-recovery-state-model.svg`.

## Required elements

- State groups: `Performing`, `Potential delinquency`, `Confirmed arrears`, `Treatment in progress`, `Promise or arrangement monitored`, `Restructuring review`, `Restructured and monitored`, `Recovery referred`, `Recovery or workout in progress`, `Operationally resolved`, and `Closed and retained`.
- Parallel financial-status markers `Allowance changed`, `Write-off authorised`, and `Recovery proceeds received`, tied to `HB-ACC-11 Credit Loss Allowance Changed`, `HB-ACC-12 Credit Exposure Written Off` and `HB-ACC-13 Recovery Proceeds Received`; these are not replacements for the business states.
- Applications `HB-APP-027 Loan and Facility Servicing`, `HB-APP-031 Collections Management`, `HB-APP-032 Recovery and Workout Management`, and `HB-APP-058 Product Subledger Platform`; interfaces `HB-INT-032 Credit Delinquency Event`, `HB-INT-035 Collections to Recovery Handover`, `HB-INT-041 Recovery Accounting Event`; control `HB-CTRL-13 Collections Conduct and Treatment Review`; reconciliation `HB-REC-011 Collections Cash and Receivable`.
- Entry and exit actions must name the responsible application or role and the evidence retained.

## Required relationships

Transitions must use events and guards such as `governed delinquency trigger`, `arrears confirmed`, `promise kept`, `treatment fails`, `restructure authorised by accountable credit role`, `restructure declined`, `recovery accepted`, `obligation resolved`, and `retention conditions met`. Provide return-to-performing or cured paths from confirmed arrears and treatment. `HB-INT-035` transfers ownership only after acceptance. Write-off may occur during recovery without forcing operational closure.

## Main flow or structure

Read left to right across three composite regions: servicing, collections and recovery. A separate orthogonal accounting strip shows accounting consequences linked by labelled dependency arrows, preventing accounting and operational states from being conflated.

## Alternative and exception flows

Show false or corrected delinquency signal, broken promise, repeated arrears, restructuring rejected, legal or external recovery dependency, write-off with continued recovery, recovery proceeds after write-off, and closure blocked by unresolved cash or evidence. No elapsed-time guard or legal deadline may appear.

## Scope

Scope is a conceptual state model for `HB-SCN-08`. State names are Horizon Bank author-model review terms, not universal regulatory or contractual definitions.

## Exclusions

Exclude credit origination, exact default definitions, expected credit loss stages, enforcement procedure, customer-contact rules, numeric ageing bands, journal entries and BIAN mappings.

## Accessibility requirements

State groups must have text headings and visible boundaries. Every transition has a readable event or guard. Accounting markers use a distinct square information/control form and labels, not colour alone. Use solid red labelled transitions or solid red labelled callout borders for exception paths. Minimum text size after placement is 12 pt on the spread; avoid curved lines crossing state labels.

## Source references

[BCBS-CREDIT-RISK-PRINCIPLES-2025], [IFRS-9-2026], Horizon Bank scenario, application, interface, accounting-event, reconciliation and control catalogues.

## Chapter placement and caption

Place immediately after the candidate collections lifecycle code block under `## Collections, restructuring and recovery` and before the paragraph beginning `The exact states, contact rules and customer protections depend`.

Publication caption: `Figure FIG-40-02. Delinquency to recovery state model. It separates servicing, collections and recovery states from related accounting consequences and shows cure, restructure, write-off and later recovery paths without prescribing jurisdictional thresholds.`

## Publication target

Two-page spread, 9.0 by 7.0 inches.

## Review criteria

- All eleven named business states and three accounting markers are visible.
- Every state except the initial and final states has at least one inbound and outbound transition.
- At least two cure or return paths and six exception paths are shown.
- `HB-ACC-12` does not transition directly to `Closed and retained`.
- No numerical ageing, legal deadline, default rule or IFRS stage is invented.
- No clipping, overlap or text below 12 pt after placement occurs on the spread.
