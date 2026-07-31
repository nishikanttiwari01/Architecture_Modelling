# FIG-50-02: Payment responsibility boundary example

## Purpose

Show the distinct logical responsibilities for payment initiation, orchestration, routing and clearing, settlement, investigation, correspondent banking and foreign exchange, together with the contracts that preserve authority across them.

## Audience

Payments architects, software and integration engineers, data owners, service owners, operations teams and team leads.

## Question answered

How do payment initiation, orchestration, routing, clearing and settlement boundaries differ, and what prevents the example from being read as seven microservices?

## Notation

PlantUML component view using `diagrams/styles/part-v-plantuml-style.puml`. Components represent governed logical applications only.

- Editable source: `diagrams/source/plantuml/FIG-50-02-payment-responsibility-boundary-example.puml`
- Publication export: `diagrams/exported/svg/FIG-50-02-payment-responsibility-boundary-example.svg`

## Required elements

- `HB-APP-033 Payment Initiation Service`: payment instruction authority before acceptance.
- `HB-APP-034 Payment Orchestration`: payment execution state and orchestration journal.
- `HB-APP-035 Payment Routing and Clearing`: clearing route and exchange-state authority.
- `HB-APP-036 Settlement and Nostro Management`: settlement obligation and nostro-position authority.
- `HB-APP-037 Payment Investigations and Exceptions`: investigation and repair responsibility.
- `HB-APP-038 Correspondent Banking Management`: correspondent relationship and exchange responsibility.
- `HB-APP-039 Foreign Exchange Pricing and Booking`: quote and deal responsibility.
- Authority boundaries `HB-SOR-08 Payment Instruction and Processing Authority` and `HB-SOR-09 Settlement and Correspondent Position Authority`.
- External context `HB-EXT-004 Cross-Border Financial Messaging Network` and `HB-EXT-005 Correspondent Banking Connectivity`.

## Required relationships

- `HB-APP-010 Customer Entitlement and Mandate Service` -> `HB-APP-034`: `HB-INT-015 Payment Entitlement Decision`.
- `HB-APP-033` -> `HB-APP-034`: `HB-INT-036 Accepted Payment Command`.
- `HB-APP-034` -> `HB-APP-035`: `HB-INT-037 Payment Clearing Instruction`.
- `HB-APP-039` -> `HB-APP-034`: `HB-INT-038 Foreign Exchange Quote`.
- `HB-APP-035` -> `HB-APP-038` through `HB-EXT-004`: `HB-INT-105 Cross-Border Financial Message`.
- `HB-APP-038` -> `HB-APP-036` through `HB-EXT-005`: `HB-INT-065 Correspondent Settlement Instruction`.
- `HB-APP-036` -> `HB-APP-056 Funding and Liquidity Management`: `HB-INT-066 Intraday Settlement Position Event`.
- `HB-APP-038` -> `HB-APP-037` through `HB-EXT-005`: `HB-INT-067 Correspondent Investigation Exchange`.

## Main flow or structure

Read left to right from initiation to orchestration, routing/clearing and settlement. Put investigation below the main path, correspondent banking between clearing and settlement external boundaries, and foreign exchange above orchestration. Enclose the components in `Horizon Bank logical application responsibilities`, with a visible note: `Not a microservice or deployment diagram`.

## Alternative and exception flows

Show entitlement denial ending before `HB-INT-036`; screening referral as a held orchestration state; duplicate command resolved by `HB-CTRL-15 Payment Duplicate and Idempotency Control`; timeout, return or enquiry routing to `HB-APP-037`; and settlement uncertainty requiring `HB-REC-014 Settlement Account and Payment Ledger` and `HB-REC-015 Correspondent Cash and Nostro` before replay or closure.

## Scope

Scope is logical application responsibility in cross-border payment.

## Exclusions

Exclude software-service internals, deployment units, teams, databases, named schemes, physical protocols and exact BIAN Service Domains. Do not draw `HB-BIAN-02` as a component; if mentioned, label it `candidate, Pending / Unverified` in a note only.

## Accessibility requirements

Each component includes `Logical application` and its ID. Synchronous API, command, message, event and workflow relationships have explicit text labels and line patterns defined in a legend. Direction must remain visible without colour. Minimum text sizes are 14 pt and 12 pt.

## Source references

- `[BIAN-14-MAPPING-PV49-52]`
- `examples/horizon-bank/applications.md`
- `examples/horizon-bank/interfaces.md`
- `examples/horizon-bank/systems-of-record.md`
- `examples/horizon-bank/reconciliations.md`

## Chapter placement and publication caption

Place after the payment application table and explanatory paragraphs in `## Worked boundary assessment: payments`, before `## Avoiding a distributed monolith`.

`Figure FIG-50-02. Logical payment-responsibility boundaries at Horizon Bank. Exact API, command, message, event and workflow directions connect distinct authorities; the boxes are logical applications, not seven microservices or one-to-one BIAN implementations.`

## Page target

Two-page landscape spread, maximum live area 10.0 by 7.0 inches, with no critical content in the central 0.5-inch gutter band.

## Review criteria

- All seven logical applications, both authorities and both external contexts appear.
- All eight interface directions match the catalogue exactly, especially `HB-INT-015`, `HB-INT-036` and `HB-INT-037`.
- Every component says `Logical application`; no component says microservice, container or deployment.
- Entitlement denial cannot reach `HB-INT-036`; uncertainty routes to investigation and reconciliation.
- No more than six connector crossings and none crosses the gutter or a component label.
- No clipping or overlap; all line patterns are defined and readable in greyscale.
