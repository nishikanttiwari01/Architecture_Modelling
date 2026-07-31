# FIG-42-01: Card issuing, processing and acquiring model

## Purpose

Separate cardholder issuing, shared processing, scheme exchange and merchant acquiring responsibilities across the full card transaction lifecycle.

## Audience

Cards, merchant services, fraud, operations, security and architecture stakeholders.

## Question answered

Which responsibilities belong to issuer, processor, scheme, acquirer and merchant?

## Notation

Editable Draw.io responsibility model using the Part V palette and shape conventions. Editable source: `diagrams/source/drawio/FIG-42-01-card-issuing-processing-acquiring-model.drawio`. Publication export: `diagrams/exported/svg/FIG-42-01-card-issuing-processing-acquiring-model.svg`.

## Required elements

- Products `HB-PRD-11 Card Issuing`, `HB-PRD-12 Merchant Acquiring`, `HB-PRD-13 Card Processing Services`, within `HB-PRD-08 Cards and Merchant Services`.
- Responsibility columns `Cardholder and issuer`, `Shared processing`, `HB-EXT-006 Card Scheme Network`, `Acquirer`, and `Merchant and acceptance`.
- Applications `HB-APP-040 Card Issuing Management`, `HB-APP-041 Card Authorisation`, `HB-APP-042 Card Processing and Clearing`, `HB-APP-043 Card Fraud Decisioning`, `HB-APP-044 Card Disputes and Chargebacks`, `HB-APP-045 Merchant Acquiring Management`, `HB-APP-046 Merchant Transaction Gateway`.
- Interfaces `HB-INT-042 Card Authorisation Message`, `HB-INT-044 Card Fraud Decision`, `HB-INT-045 Card Fraud Case Handover`, `HB-INT-046 Merchant Transaction Submission`, `HB-INT-070 Card Clearing and Acquiring Exchange`, `HB-INT-071 Card Dispute Network File`, `HB-INT-104 Merchant Acceptance Network Exchange`.
- Authorities `HB-SOR-10 Card Product and Credential Authority`, `HB-SOR-11 Card Authorisation and Clearing Authority`, `HB-SOR-12 Merchant and Acquiring Authority`; controls `HB-CTRL-18 Card Authorisation and Fraud Decision`, `HB-CTRL-19 Card Clearing, Dispute and Chargeback Control`, `HB-CTRL-20 Merchant Onboarding, Acceptance and Funding Control`; reconciliations `HB-REC-017 Card Authorisation to Presentment`, `HB-REC-018 Card Clearing and Settlement`, `HB-REC-019 Card Dispute and Chargeback`, `HB-REC-020 Merchant Funding and Acquiring Settlement`.

## Required relationships

Show issuer responsibility for credential and authorisation decision, processor responsibility for accepted clearing, scheme as external exchange, acquirer responsibility for merchant agreement and funding, and gateway responsibility for acceptance messages rather than final transaction authority. Show authorisation, presentment, clearing, settlement, dispute and merchant funding as distinct relationships. Scheme membership, message version, deadlines and stand-in authority remain gaps.

## Main flow or structure

Use five aligned responsibility columns and three horizontal lifecycle bands: setup, transaction processing, and dispute or settlement. A bottom authority and reconciliation band shows where issuer, clearing and merchant records must agree.

## Alternative and exception flows

Show declined authorisation, fraud referral, reversal, presentment without expected authorisation, late or duplicate item, dispute or chargeback, merchant-funding hold and reconciliation break. Mark token or personal identification number authority, 3-D Secure interface and scheme stand-in policy as governed gaps.

## Scope

Scope is the logical card issuing, processing and acquiring model.

## Exclusions

Exclude scheme certification, message fields, PCI compliance proof, exact authentication rules, billing and rewards design, pricing, network deadlines, physical deployment and exact BIAN mappings.

## Accessibility requirements

Columns and lifecycle bands have text labels and borders. External scheme uses a dashed boundary. Authority uses labels and shapes, not colour alone. Exception connectors are solid red labelled connectors; dashed styling is reserved for external, asynchronous or dependency relationships. Minimum text size after placement is 12 pt on the spread.

## Source references

[PCI-DSS-4.0.1], [CPMI-PAYMENT-GLOSSARY-2016], [BIAN-SERVICE-LANDSCAPE-14], Horizon Bank card catalogues.

## Chapter placement and caption

Place immediately after the product table under `## What is the card and acquiring domain?` and before `## Issuing and credential lifecycle`.

Publication caption: `Figure FIG-42-01. Card issuing, processing and acquiring model. It separates issuer, processor, scheme, acquirer and merchant responsibilities across setup, authorisation, clearing, settlement, dispute and merchant funding.`

## Publication target

Two-page spread, 9.0 by 7.0 inches.

## Review criteria

- Exactly five responsibility columns and three lifecycle bands are visible.
- All seven applications, seven interfaces and three authorities use exact IDs and names.
- Authorisation, clearing, settlement, dispute and merchant funding remain distinct.
- At least six exception paths and three governed gaps are labelled.
- No scheme rule, membership, deadline or BIAN equivalence is asserted.
- No text is below 12 pt after placement on the spread and no more than three connectors cross at one point.
