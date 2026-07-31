# FIG-42-02: Card transaction, fraud and dispute sequence

## Purpose

Trace a card purchase from acceptance and authorisation through presentment, settlement and a later fraud or dispute case.

## Audience

Cards, fraud, disputes, merchant operations, finance and architecture stakeholders.

## Question answered

How do authorisation, clearing, fraud response, chargeback and settlement interact?

## Notation

PlantUML sequence diagram using the Part V shared style. Editable source: `diagrams/source/plantuml/FIG-42-02-card-transaction-fraud-dispute-sequence.puml`. Publication export: `diagrams/exported/svg/FIG-42-02-card-transaction-fraud-dispute-sequence.svg`.

## Required elements

- Scenario `HB-SCN-10 Authorise, Clear and Dispute a Card Purchase`.
- Participants: Cardholder; Merchant; `HB-APP-046 Merchant Transaction Gateway`; `HB-APP-045 Merchant Acquiring Management`; `HB-EXT-006 Card Scheme Network`; `HB-APP-042 Card Processing and Clearing`; `HB-APP-041 Card Authorisation`; `HB-APP-043 Card Fraud Decisioning`; linked account or credit authority; `HB-APP-044 Card Disputes and Chargebacks`; finance or settlement endpoint.
- Interfaces `HB-INT-104 Merchant Acceptance Network Exchange`, `HB-INT-070 Card Clearing and Acquiring Exchange`, `HB-INT-042 Card Authorisation Message`, `HB-INT-044 Card Fraud Decision`, `HB-INT-045 Card Fraud Case Handover`, `HB-INT-071 Card Dispute Network File`.
- Accounting events `HB-ACC-17 Issuer Card Purchase Cleared`, `HB-ACC-18 Merchant Settlement Payable Recognised`, `HB-ACC-19 Card Dispute or Chargeback Adjusted`; controls `HB-CTRL-18 Card Authorisation and Fraud Decision`, `HB-CTRL-19 Card Clearing, Dispute and Chargeback Control`, `HB-CTRL-20 Merchant Onboarding, Acceptance and Funding Control`; reconciliations `HB-REC-017 Card Authorisation to Presentment`, `HB-REC-018 Card Clearing and Settlement`, `HB-REC-019 Card Dispute and Chargeback`, `HB-REC-020 Merchant Funding and Acquiring Settlement`.

## Required relationships

The merchant acceptance path reaches the gateway, processing and issuer. Fraud decisioning supplies `HB-INT-044` to card authorisation, which returns a decision via processing and scheme. Later presentment and clearing are separate from authorisation. The optional fraud hand-off uses `HB-INT-045` from `HB-APP-043` to `HB-APP-044`; external dispute exchange uses `HB-INT-071` between `HB-APP-044` and processing through the scheme boundary. Financial adjustment follows a governed case outcome.

## Main flow or structure

Use sequence groups `Authorise`, `Present and settle`, and `Later claim and dispute`. Place a clear time break before the later dispute. Authority notes distinguish authorisation decision, accepted clearing item and dispute case.

## Alternative and exception flows

Show declined fraud or funds decision, reversal, partial or duplicate presentment, presentment without expected authorisation, clearing or settlement break, fraud-triggered protective action, customer claim rejected or accepted, chargeback or representment, and merchant funding hold. Label 3-D Secure, token authority, stand-in processing and scheme deadlines as gaps rather than invented messages.

## Scope

Scope is one purchase and optional later dispute.

## Exclusions

Exclude scheme message fields, timing rules, authentication obligations, provisional-credit rules, PCI assessment, credit-card billing, rewards, physical endpoints and exact BIAN mappings.

## Accessibility requirements

External scheme and merchant use dashed external styling. Every message has a verb and interface ID where governed. The time break is textual. Exception `alt` fragments use solid red labelled borders and textual outcomes; their message connectors remain solid. Minimum text size after placement is 12 pt on the spread; no participant label may wrap beyond three lines.

## Source references

[PCI-DSS-4.0.1], [CPMI-PAYMENT-GLOSSARY-2016], [BIAN-SERVICE-LANDSCAPE-14], Horizon Bank card catalogues.

## Chapter placement and caption

Place immediately after the three-paragraph trace under `## Worked traceability: purchase and later dispute` and before the paragraph beginning `The scenario exposes, rather than conceals`.

Publication caption: `Figure FIG-42-02. Card transaction, fraud and dispute sequence. It separates the real-time authorisation and fraud decision from later presentment, settlement, customer claim and chargeback processing.`

## Publication target

Two-page spread, 9.0 by 7.0 inches.

## Review criteria

- At least eleven participants or endpoints are visible in lifecycle order.
- All six governed interfaces use catalogue directions.
- A visible time break separates authorisation from presentment and later dispute.
- At least nine exception or alternative paths are shown.
- Authorisation is never labelled clearing or settlement, and dispute does not overwrite the clearing record.
- No clipping, overlap or text below 12 pt after placement occurs on the spread.
