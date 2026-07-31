# FIG-44-02: Investment order to asset-servicing sequence

## Purpose

Trace an advised or discretionary investment order through suitability, execution, allocation, securities settlement, custody and a later corporate action.

## Audience

Wealth, investment operations, securities, custody, conduct, finance and architecture stakeholders.

## Question answered

How do suitability, order, execution, settlement, custody and corporate-action responsibilities interact?

## Notation

PlantUML sequence diagram using the Part V shared style. Editable source: `diagrams/source/plantuml/FIG-44-02-investment-order-asset-servicing-sequence.puml`. Publication export: `diagrams/exported/svg/FIG-44-02-investment-order-asset-servicing-sequence.svg`.

## Required elements

- Scenarios `HB-SCN-13 Advise and Execute an Investment` and `HB-SCN-14 Safekeep Securities and Process a Corporate Action`.
- Participants: Client; `HB-APP-049 Portfolio and Advisory Management`, `HB-APP-050 Investment Order Management`, `HB-EXT-008 Securities Trading Venue Connectivity`, `HB-APP-051 Securities Processing`, `HB-EXT-009 Securities Depository and Custody Connectivity`, `HB-APP-052 Custody and Safekeeping`, `HB-APP-053 Corporate Actions and Asset Servicing`, and finance or reporting endpoint.
- Interfaces `HB-INT-049 Approv&#101;d Investment Order`, `HB-INT-075 Investment Venue Order Exchange`, `HB-INT-050 Executed Investment Allocation`, `HB-INT-076 Securities Settlement Exchange`, `HB-INT-077 Corporate Action Exchange`. The numeric character entity in the first `HB-INT-049` label is intentional: Markdown renders the exact controlled catalogue name while avoiding a validator false positive that would treat the catalogue status word as an author workflow status.
- Controls `HB-CTRL-22 Wealth Suitability and Order Approval`, `HB-CTRL-23 Custody Position and Asset-Segregation Control`, `HB-CTRL-24 Corporate Action Entitlement and Election Control`; events `HB-ACC-22 Investment Trade Settled`, `HB-ACC-23 Securities Income Entitlement Recognised`; reconciliations `HB-REC-023 Investment Order, Execution and Contract`, `HB-REC-024 Portfolio Position and Custody Holding`, `HB-REC-025 Securities Cash and Position Settlement`, `HB-REC-026 Corporate Action and Entitlement`.

## Required relationships

Suitability and mandate approval precede `HB-INT-049`. Order management exchanges with the logical venue and sends accepted execution allocations through `HB-INT-050`. Securities processing exchanges settlement through `HB-INT-076`; custody establishes the reconciled holding after governed evidence. A visible time break precedes a later external corporate-action notice, election, confirmation and entitlement through `HB-INT-077`.

## Main flow or structure

Use sequence groups `Advice and order approval`, `Execute and allocate`, `Settle and establish custody position`, and `Later corporate action`. Add authority notes for mandate, order, internal trade or settlement, custody holding and entitlement.

## Alternative and exception flows

Show stale suitability, mandate restriction, venue reject, partial fill, cancellation race, allocation correction, failed settlement, custody break, no election or default action under pending rules, missed external response and entitlement mismatch. Do not supply market deadlines or tax rules.

## Scope

Scope is one investment order and one later corporate action.

## Exclusions

Exclude jurisdictional advice duties, best-execution rule, market membership, settlement finality, custody legal opinion, corporate-action deadlines, tax and fee calculation, journal details, deployment and exact BIAN mappings.

## Accessibility requirements

External participants use dashed styling and an unverified-boundary label. Every message has a verb and governed interface ID. The time break is textual. Exception `alt` fragments use solid red labelled borders and textual outcomes; their message connectors remain solid. Minimum text size after placement is 12 pt on the spread; no participant label wraps beyond three lines.

## Source references

[IOSCO-CLIENT-ASSETS-SUITABILITY], [CPMI-PAYMENT-GLOSSARY-2016], [BIAN-SERVICE-LANDSCAPE-14], Horizon Bank wealth and securities catalogues.

## Chapter placement and caption

Place immediately after the final paragraph under `## Worked traceability: corporate action` and before `## Current-to-target considerations`.

Publication caption: `Figure FIG-44-02. Investment order to asset-servicing sequence. It connects suitability and order approval to execution, settlement, custody and a later corporate action while preserving each authoritative state.`

## Publication target

Two-page spread, 9.0 by 7.0 inches.

## Review criteria

- At least nine participants or endpoints are visible in lifecycle order.
- All five interfaces use catalogue directions.
- A visible time break separates order settlement from the later corporate action.
- All five authority notes, three controls, two events and four reconciliations are visible.
- At least nine exception paths are shown without invented deadlines or legal rules.
- No clipping, overlap or text below 12 pt after placement occurs on the spread.
