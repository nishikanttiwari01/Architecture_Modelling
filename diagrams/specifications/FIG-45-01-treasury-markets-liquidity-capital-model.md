# FIG-45-01: Treasury, markets, liquidity and capital model

## Purpose

Show how dealing, positions, independent risk, funding, liquidity, asset and liability management, capital, settlement and finance relate without collapsing them into one treasury system.

## Audience

Treasury, markets, risk, finance, operations and architecture stakeholders.

## Question answered

How do dealing, positions, funding, liquidity, asset-liability management and capital relate?

## Notation

Editable Draw.io responsibility model using the Part V palette and shape conventions. Editable source: `diagrams/source/drawio/FIG-45-01-treasury-markets-liquidity-capital-model.drawio`. Publication export: `diagrams/exported/svg/FIG-45-01-treasury-markets-liquidity-capital-model.svg`.

## Required elements

- Domains `HB-DOM-101 Funding and Liquidity`, `HB-DOM-102 Asset and Liability Management and Capital`, `HB-DOM-103 Markets and Trading`, `HB-DOM-104 Treasury Operations`; capability `HB-CAP-100 Treasury, Markets and Balance-Sheet Management`; processes `HB-PROC-139 Plan and Execute Funding and Liquidity`, `HB-PROC-140 Manage Balance-Sheet Structure and Capital`, `HB-PROC-141 Trade and Manage Market Positions`, `HB-PROC-142 Confirm, Settle and Control Treasury Transactions`.
- Applications `HB-APP-054 Treasury Trading and Position Management`, `HB-APP-055 Market and Counterparty Risk`, `HB-APP-056 Funding and Liquidity Management`, `HB-APP-057 Asset Liability and Capital Management`, `HB-APP-036 Settlement and Nostro Management`, `HB-APP-058 Product Subledger Platform`, `HB-APP-059 General Ledger`, `HB-APP-081 Enterprise Analytical Data Platform`.
- Information concepts: Treasury Trade, Position, Valuation, Cash-flow Forecast, Liquidity Position, Funding Plan, ALM Scenario, Capital Plan, Funds Transfer Pricing Result, Settlement Obligation and Ledger Balance.
- Interfaces `HB-INT-066 Intraday Settlement Position Event`, `HB-INT-068 Treasury Foreign Exchange Booking`, `HB-INT-078 Market Risk Position Feed`, `HB-INT-079 Treasury Liquidity Position Event`, `HB-INT-080 Balance-Sheet Analytical Feed`, `HB-INT-081 Treasury Accounting Event`, `HB-INT-082 Subledger Journal Batch`; authorities `HB-SOR-18 Treasury Trade and Position Authority` and `HB-SOR-04 General Ledger Authority`.
- Controls `HB-CTRL-25 Treasury Dealing Authority and Confirmation`, `HB-CTRL-26 Market Data and Valuation Control`, `HB-CTRL-27 Liquidity Position and Funding Decision Control`; reconciliations `HB-REC-027 Treasury Trade Confirmation`, `HB-REC-028 Treasury Position, Cashflow and Ledger`, `HB-REC-029 Liquidity Position and Cash Availability`; critical operation `HB-CRIT-14 Manage Intraday Liquidity and Funding`.

## Required relationships

Show trading owning trades and positions, independent risk consuming `HB-INT-078`, liquidity consuming settlement and position events over `HB-INT-066` and `HB-INT-079`, ALM and capital consuming governed analytical feed `HB-INT-080`, and treasury events reaching finance over `HB-INT-081` and `HB-INT-082`. Settlement, risk and finance must not be subordinate children of trading. Analytical results do not update trade or ledger authority.

## Main flow or structure

Use four responsibility columns: decision and dealing; independent measurement and challenge; settlement and finance; balance-sheet and management analysis. Add a lower authority and evidence band, and a surrounding business boundary for the four governed domains.

## Alternative and exception flows

Show stale market or settlement data, unconfirmed trade, valuation exception, risk or funding limit breach, liquidity shortfall, failed settlement, accounting-event rejection and reconciliation break. Mark external treasury-to-market execution interface, model inventory authorised by the accountable model owner, regulatory threshold applicability and quantitative resilience objectives as governed gaps.

## Scope

Scope is a logical treasury, markets, liquidity, ALM and capital responsibility model.

## Exclusions

Exclude trading-product detail, market connectivity, regulatory calculations and thresholds, hedge accounting, legal-entity policy, journal entries, physical deployment and exact BIAN mappings.

## Accessibility requirements

Responsibility columns and authorities use text plus border cues. Independent challenge uses an explicit `independent oversight` label. Information uses square or database shapes. Exceptions use solid red labelled connectors or solid red labelled callout borders; dashed styling is reserved for asynchronous or dependency relationships. Minimum text size after placement is 12 pt on the spread.

## Source references

[BCBS-LIQUIDITY-RISK-2008], [BCBS-IRRBB-2024], [BIAN-SERVICE-LANDSCAPE-14-PV45-48], Horizon Bank treasury catalogues.

## Chapter placement and caption

Place immediately after the application table under `## Applications and authoritative information` and before the paragraph beginning `The core information domain is`.

Publication caption: `Figure FIG-45-01. Treasury, markets, liquidity and capital model. It separates dealing, independent risk, funding and liquidity, balance-sheet analysis, settlement and financial books while showing their governed information exchanges.`

## Publication target

Two-page spread, 9.0 by 7.0 inches.

## Review criteria

- All four domains, eight applications, eleven information concepts, seven interfaces and two authorities are visible.
- Independent risk, settlement and finance are visibly outside trading authority.
- `HB-INT-066`, `HB-INT-078`, `HB-INT-079`, `HB-INT-080`, `HB-INT-081` and `HB-INT-082` use catalogue directions.
- At least seven exception paths and four governed gaps are labelled.
- No regulatory ratio, threshold, recovery objective, market interface or BIAN mapping is invented.
- No text is below 12 pt after placement on the spread and no more than three connectors cross at one point.
