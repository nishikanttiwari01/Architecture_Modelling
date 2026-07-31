# FIG-40-01: Credit-risk lifecycle

## Purpose

Show how limits, collateral, exposure monitoring, impairment-related information, collections and recovery remain connected after credit is disbursed.

## Audience

Credit-risk, collections, finance, legal, operations and architecture stakeholders.

## Question answered

How do limits, collateral, exposure, impairment, collections and recovery interact?

## Notation

Editable Draw.io lifecycle view using the Part V palette and shape conventions. Editable source: `diagrams/source/drawio/FIG-40-01-credit-risk-lifecycle.drawio`. Publication export: `diagrams/exported/svg/FIG-40-01-credit-risk-lifecycle.svg`.

## Required elements

- Context `HB-VS-05 Provide and Manage Credit`, `HB-DOM-043 Limits, Collateral and Exposure`, `HB-DOM-044 Collections, Restructuring and Recovery`, and `HB-SCN-08 Manage Delinquency, Restructuring and Recovery`.
- Capabilities `HB-CAP-045 Limit Management`, `HB-CAP-046 Collateral Management`, `HB-CAP-047 Credit Exposure Management`, `HB-CAP-048 Collections Management`, `HB-CAP-049 Restructuring and Recovery Management`.
- Applications `HB-APP-027 Loan and Facility Servicing`, `HB-APP-028 Collateral Management`, `HB-APP-029 Limit and Covenant Management`, `HB-APP-030 Credit Exposure Aggregation`, `HB-APP-031 Collections Management`, `HB-APP-032 Recovery and Workout Management`, `HB-APP-058 Product Subledger Platform`, `HB-APP-060 Enterprise Reconciliation`.
- Interfaces `HB-INT-032 Credit Delinquency Event`, `HB-INT-033 Collateral and Limit Update`, `HB-INT-034 Exposure Position Event`, `HB-INT-035 Collections to Recovery Handover`, `HB-INT-041 Recovery Accounting Event`.
- Controls `HB-CTRL-11 Collateral Eligibility, Valuation and Lien Control`, `HB-CTRL-12 Limit, Covenant and Exposure Monitoring`, `HB-CTRL-13 Collections Conduct and Treatment Review`, `HB-CTRL-28 Accounting-Event Completeness and Mapping`; reconciliations `HB-REC-009 Collateral and Secured Exposure`, `HB-REC-010 Limit Utilisation and Exposure`, `HB-REC-011 Collections Cash and Receivable`; accounting events `HB-ACC-11 Credit Loss Allowance Changed`, `HB-ACC-12 Credit Exposure Written Off`, `HB-ACC-13 Recovery Proceeds Received`.

## Required relationships

Show facility servicing as source for repayment state, collateral updates to limits, exposure as a derived governed measure, and collections as treatment work. `HB-INT-032` and `HB-INT-034` terminate at `HB-APP-076 Enterprise Event Streaming Platform`; label platform-to-consumer delivery as a catalogue gap. `HB-INT-035` is an accepted workflow hand-off from collections to recovery. Write-off is an accounting action and does not automatically close recovery.

## Main flow or structure

Use a circular lifecycle around a central `Exposure position at effective time` concept. The upper arc covers limits, utilisation, collateral and monitoring. The lower arc covers arrears, collections, restructuring, recovery, accounting consequences and closure. A side authority panel separates source, derived and accounting records.

## Alternative and exception flows

Show covenant or limit breach, stale or incomplete exposure feed, valuation or lien exception, cured arrears, restructure authorised by the accountable credit role, recovery referral, authorised write-off with continuing recovery, recovered cash, and reconciliation break. No transition threshold or enforcement rule is to be invented.

## Scope

Scope is the governed lifecycle after approval and through resolution.

## Exclusions

Exclude detailed origination, expected credit loss calculation, legal enforcement procedure, customer-treatment rules, numerical thresholds, netting rules, accounting journals, deployment topology and exact BIAN mappings.

## Accessibility requirements

Every lifecycle sector has a text heading, stereotype and border cue. Direction is shown with arrowheads and verbs. Exception paths use solid red labelled connectors or solid red labelled callout borders; dashed styling is reserved for asynchronous or dependency relationships. Minimum text size after placement is 12 pt on the spread; the authority legend must work in greyscale.

## Source references

[BCBS-CREDIT-RISK-PRINCIPLES-2025], [IFRS-9-2026], [BIAN-SERVICE-LANDSCAPE-14], Horizon Bank credit-risk catalogues.

## Chapter placement and caption

Place immediately after the concept table under `## Separate the key concepts` and before `## Limits and utilisation`.

Publication caption: `Figure FIG-40-01. Credit-risk lifecycle. It connects limits, collateral, exposure, monitoring, customer treatment, recovery and accounting while preserving their separate authorities and evidence.`

## Publication target

Two-page spread, 9.0 by 7.0 inches.

## Review criteria

- All five capabilities, eight applications, five interfaces, four controls and three reconciliations are visible.
- Both event-platform delivery gaps are explicitly labelled.
- Write-off and closure are separate, and a recovery-after-write-off path is visible.
- Exposure is labelled derived and is not equated with limit, principal or accounting carrying amount.
- No more than three connectors cross at one point; no text is below 12 pt after placement on the spread.
- No unverified policy, jurisdiction rule or BIAN equivalence appears.
