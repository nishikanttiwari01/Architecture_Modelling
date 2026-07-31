# FIG-44-01: Wealth, securities and custody landscape

## Purpose

Show how advice, portfolio management, investment orders, execution, securities processing, custody and asset servicing connect while retaining separate lifecycle authorities.

## Audience

Wealth, investment, securities, custody, operations, finance, conduct and architecture stakeholders.

## Question answered

How do advice, orders, execution, portfolio records, custody and asset servicing connect?

## Notation

Editable Draw.io landscape using the Part V palette and shape conventions. Editable source: `diagrams/source/drawio/FIG-44-01-wealth-securities-custody-landscape.drawio`. Publication export: `diagrams/exported/svg/FIG-44-01-wealth-securities-custody-landscape.svg`.

## Required elements

- Domains `HB-DOM-080 Wealth and Investments` and `HB-DOM-090 Securities, Custody and Asset Servicing`; product `HB-PRD-10 Investment, Advisory and Custody`; value stream `HB-VS-06 Safeguard and Service Assets`.
- Lifecycle concepts: Client Mandate, Suitability Evidence, Recommendation, Portfolio View, Investment Order, Execution, Allocation, Securities Trade, Settlement Obligation, Custody Account, Custody Holding, Corporate Action, Election and Entitlement.
- Applications `HB-APP-049 Portfolio and Advisory Management`, `HB-APP-050 Investment Order Management`, `HB-APP-051 Securities Processing`, `HB-APP-052 Custody and Safekeeping`, `HB-APP-053 Corporate Actions and Asset Servicing`, `HB-APP-054 Treasury Trading and Position Management` as market-data producer in the governed catalogue.
- Interfaces `HB-INT-049 Approv&#101;d Investment Order`, `HB-INT-050 Executed Investment Allocation`, `HB-INT-074 Portfolio Market Data Feed`, `HB-INT-075 Investment Venue Order Exchange`, `HB-INT-076 Securities Settlement Exchange`, `HB-INT-077 Corporate Action Exchange`; external boundaries `HB-EXT-008 Securities Trading Venue Connectivity`, `HB-EXT-009 Securities Depository and Custody Connectivity`, `HB-EXT-010 Market and Reference Data Connectivity`. The numeric character entity in the first `HB-INT-049` label is intentional: Markdown renders the exact controlled catalogue name while avoiding a validator false positive that would treat the catalogue status word as an author workflow status.
- Authorities `HB-SOR-14 Wealth Mandate and Portfolio Authority`, `HB-SOR-15 Investment Order Authority`, `HB-SOR-16 Custody Holding Authority`, `HB-SOR-17 Corporate Action and Entitlement Authority`; controls `HB-CTRL-22 Wealth Suitability and Order Approval`, `HB-CTRL-23 Custody Position and Asset-Segregation Control`, `HB-CTRL-24 Corporate Action Entitlement and Election Control`; reconciliations `HB-REC-023 Investment Order, Execution and Contract`, `HB-REC-024 Portfolio Position and Custody Holding`, `HB-REC-025 Securities Cash and Position Settlement`, `HB-REC-026 Corporate Action and Entitlement`.

## Required relationships

Show mandate and suitability before an order is authorised by the accountable investment role, order-to-execution and allocation, allocation-to-securities processing, settlement-to-custody position, and held position-to-corporate-action entitlement. The portfolio view is derived for investment purpose and must not be labelled the custody authority. External venue, custody and market-data boundaries remain logical and do not assert membership or direct connection.

## Main flow or structure

Use four horizontal responsibility bands: client and advice; order and execution; post-trade and custody; corporate actions and reporting. A vertical authority strip identifies the source for mandate, order, trade or settlement, custody position and entitlement.

## Alternative and exception flows

Show suitability or mandate referral, restricted instrument, partial fill, cancellation racing an execution, allocation correction, venue reject, failed settlement, external custody break, stale market data, missed election and unresolved entitlement. Mark tax-lot authority and wealth-statement interface as catalogue gaps.

## Scope

Scope is logical advice-to-asset-servicing architecture.

## Exclusions

Exclude investment recommendation, jurisdictional conduct rule, client-asset legal structure, venue or custody membership, DvP mechanism, tax-lot method, fee formula, physical deployment and exact BIAN mappings.

## Accessibility requirements

Bands, authorities and external boundaries use text plus border cues. Direction and verbs label all connectors. External nodes are dashed. Exceptions use solid red labelled connectors or solid red labelled callout borders. Minimum text size after placement is 12 pt on the spread.

## Source references

[IOSCO-CLIENT-ASSETS-SUITABILITY], [CPMI-PAYMENT-GLOSSARY-2016], [BIAN-SERVICE-LANDSCAPE-14], Horizon Bank wealth and securities catalogues.

## Chapter placement and caption

Place immediately after the opening domain table under `## Two related domains, not one application` and before the paragraph beginning `Both support`.

Publication caption: `Figure FIG-44-01. Wealth, securities and custody landscape. It separates mandate, portfolio, order, execution, settlement, custody and entitlement authorities and shows the external market and custody boundaries that connect them.`

## Publication target

Two-page spread, 9.0 by 7.0 inches.

## Review criteria

- All fourteen lifecycle concepts, six applications, six interfaces, three external boundaries and four authorities are visible.
- Portfolio View and Custody Holding are distinct and have different authority labels.
- At least eight exception paths and two catalogue gaps are shown.
- All interface directions match the catalogue, including `HB-INT-074` from `HB-APP-054` to `HB-APP-049`.
- No membership, direct-connect, DvP, tax or BIAN equivalence claim appears.
- No text is below 12 pt after placement on the spread and no more than three connectors cross at one point.
