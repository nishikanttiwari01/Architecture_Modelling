# FIG-45-02: Trade-to-position-to-ledger sequence

## Purpose

Trace an authorised treasury transaction through trade capture, independent risk and valuation, settlement, liquidity, accounting and reconciliation.

## Audience

Treasury, market and counterparty risk, operations, liquidity, finance and architecture stakeholders.

## Question answered

How does a treasury transaction affect positions, limits, collateral, liquidity and accounting?

## Notation

PlantUML sequence diagram using the Part V shared style. Editable source: `diagrams/source/plantuml/FIG-45-02-trade-position-ledger-sequence.puml`. Publication export: `diagrams/exported/svg/FIG-45-02-trade-position-ledger-sequence.svg`.

## Required elements

- Scenario context `HB-SCN-15 Manage a Treasury Liquidity Shortfall` and the chapter's short-term funding plus foreign-exchange-swap trace.
- Participants: Authorised treasury dealer; independent confirmer or treasury operations role; logical market or counterparty boundary; `HB-APP-054 Treasury Trading and Position Management`, `HB-APP-055 Market and Counterparty Risk`, `HB-APP-056 Funding and Liquidity Management`, `HB-APP-036 Settlement and Nostro Management`, `HB-APP-058 Product Subledger Platform`, `HB-APP-059 General Ledger`, and `HB-APP-060 Enterprise Reconciliation`.
- Interfaces `HB-INT-078 Market Risk Position Feed`, `HB-INT-079 Treasury Liquidity Position Event`, `HB-INT-066 Intraday Settlement Position Event`, `HB-INT-081 Treasury Accounting Event`, `HB-INT-082 Subledger Journal Batch`, `HB-INT-083 General Ledger Reconciliation Feed`.
- Controls `HB-CTRL-25 Treasury Dealing Authority and Confirmation`, `HB-CTRL-26 Market Data and Valuation Control`, `HB-CTRL-27 Liquidity Position and Funding Decision Control`; events `HB-ACC-16 Foreign-Exchange Deal Recognised`, `HB-ACC-24 Treasury Trade Settled`, `HB-ACC-25 Treasury Valuation Changed`, `HB-ACC-26 Funding Interest Accrued`; reconciliations `HB-REC-027 Treasury Trade Confirmation`, `HB-REC-028 Treasury Position, Cashflow and Ledger`, `HB-REC-029 Liquidity Position and Cash Availability`, `HB-REC-030 Subledger to General Ledger`.
- Limit and collateral dependencies are labelled governed responsibilities of `HB-APP-055 Market and Counterparty Risk`, `HB-APP-029 Limit and Covenant Management` and `HB-APP-028 Collateral Management`, with interface boundaries explicitly marked as catalogue gaps where no typed exchange exists.

## Required relationships

An authorised decision precedes external execution and trade capture. `HB-APP-054` sends risk, liquidity and accounting information through their governed interfaces. Independent confirmation must be a separate message or human task from the dealer's capture. Settlement updates liquidity; accounting events reach subledger, then balanced journal batch reaches the General Ledger. Reconciliation compares confirmation, position, cash and ledger populations. Do not misuse `HB-INT-068`, which carries customer FX bookings from `HB-APP-039` to `HB-APP-054`, as the missing treasury-to-market execution interface.

## Main flow or structure

Use sequence groups `Decide and execute`, `Confirm, value and control`, `Settle and update liquidity`, and `Account and reconcile`. Place authority notes on trade or position, derived risk and liquidity, settlement or nostro position, product subledger and General Ledger.

## Alternative and exception flows

Show unauthorised or limit-breaching trade, missing market-execution interface, confirmation mismatch, valuation exception, collateral or margin requirement without a registered interface, settlement failure, stale liquidity position, rejected or duplicate accounting event, rejected journal batch and reconciliation break.

## Scope

Scope is one illustrative funding or FX-swap transaction.

## Exclusions

Exclude instrument schema, market membership, execution protocol, margin rule, regulatory threshold, hedge-accounting policy, journal lines, RTO or RPO values, physical deployment and exact BIAN mappings.

## Accessibility requirements

External market or counterparty uses dashed styling and a gap note. All messages have verbs and interface IDs where governed. Catalogue gaps use neutral bordered notes, never unlabelled arrows. Exception `alt` fragments use solid red labelled borders and textual outcomes; their message connectors remain solid. Minimum text size after placement is 12 pt on the spread.

## Source references

[BCBS-LIQUIDITY-RISK-2008], [BCBS-IRRBB-2024], [BIAN-SERVICE-LANDSCAPE-14-PV45-48], Horizon Bank treasury and finance catalogues.

## Chapter placement and caption

Place immediately after the eight-step `### Required trace: short-term funding plus a foreign-exchange swap` list and before the paragraph beginning `The trace separates the liquidity decision`.

Publication caption: `Figure FIG-45-02. Trade-to-position-to-ledger sequence. It traces an authorised treasury transaction through independent control, position and liquidity effects, settlement, accounting and reconciliation and exposes missing market and collateral interfaces rather than inventing them.`

## Publication target

Two-page spread, 9.0 by 7.0 inches.

## Review criteria

- At least ten participants or role endpoints are visible in lifecycle order.
- All six governed interfaces use catalogue directions and `HB-INT-068` is absent from market execution.
- Limit, collateral and market-execution catalogue gaps are explicitly labelled.
- All four accounting events and four reconciliations are visible.
- At least eight alternative or exception paths are shown.
- No clipping, overlap, text below 12 pt after placement, invented market contract, regulatory threshold or BIAN equivalence appears.
