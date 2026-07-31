# FIG-43-01: Corporate banking and cash-management landscape

## Purpose

Show how corporate relationship, mandate, account information, cash structures, payments, collections and liquidity reporting combine without transferring account or payment authority to cash management.

## Audience

Corporate banking, cash-management, payments, treasury, operations and architecture stakeholders.

## Question answered

How do relationship, liquidity, payment, collection and information services combine?

## Notation

Editable Draw.io landscape using the Part V palette and shape conventions. Editable source: `diagrams/source/drawio/FIG-43-01-corporate-banking-cash-management-landscape.drawio`. Publication export: `diagrams/exported/svg/FIG-43-01-corporate-banking-cash-management-landscape.svg`.

## Required elements

- Context `HB-DOM-071 Corporate Coverage and Mandates`, `HB-DOM-072 Cash and Liquidity Management`, `HB-CAP-071 Corporate Relationship and Structure Management`, `HB-CAP-072 Corporate Cash Management`, `HB-CAP-073 Corporate Liquidity Structures`, `HB-CAP-074 Corporate Mandate and Bulk Instruction Management`, `HB-PROC-128 Manage Corporate Coverage, Structures and Mandates`, `HB-PROC-129 Establish and Operate Corporate Cash and Liquidity Services`, and scenario `HB-SCN-12 Operate a Corporate Cash Structure`.
- Corporate concepts: Corporate Group, Legal Person, Corporate User, Approval Mandate, Service Agreement, Physical Account, Virtual Account, Cash Structure, Sweep Instruction, Payment Status and Liquidity Position.
- Applications `HB-APP-005 Relationship Manager Workbench`, `HB-APP-006 Corporate Digital Banking`, `HB-APP-010 Customer Entitlement and Mandate Service`, `HB-APP-015 Party Master and Customer Information`, `HB-APP-020 Deposit Account Processing`, `HB-APP-047 Corporate Cash Management`, `HB-APP-033 Payment Initiation Service`, `HB-APP-034 Payment Orchestration`, `HB-APP-073 Notification and Communications Hub`.
- Interfaces `HB-INT-011 Corporate Customer Authentication`, `HB-INT-025 Corporate Payment Initiation`, `HB-INT-039 Deposit Balance and Transaction Feed`, `HB-INT-072 Cash Structure Payment Command`.
- Controls `HB-CTRL-06 Consent, Mandate and Entitlement Enforcement` and `HB-CTRL-14 Payment Instruction, Entitlement and Funds Validation`; critical operation `HB-CRIT-10 Operate Corporate Cash and Liquidity Services`; classification `HB-TECH-013 Corporate Cash Management Classification`.

## Required relationships

Show group-to-legal-person relationships, users acting through effective mandates, deposit processing supplying qualified balance and transaction information to cash management over `HB-INT-039`, and cash management issuing a movement authorised under the effective mandate to payment initiation over `HB-INT-072`. Cash management must not directly update a booked balance. Virtual accounts allocate or report against an underlying governed account rather than becoming unexplained independent balances.

## Main flow or structure

Use four bands: corporate structure and authority; channels and service setup; balances, cash structures and liquidity; payment execution and status. A side panel distinguishes authoritative party, mandate, account, cash-structure and payment records.

## Alternative and exception flows

Show mandate expired or approval incomplete, stale balance, sweep paused, cut-off missed, duplicate command, payment rejected or pending, one account unavailable, returned corporate file and reconciliation or reporting exception. Mark host-to-host transport, cross-entity pooling, legal, tax and country variants as gaps.

## Scope

Scope is corporate relationship and cash-management architecture. Trade-finance lifecycle belongs in FIG-43-02.

## Exclusions

Exclude detailed payment clearing, pooling legal opinion, tax treatment, host protocol, file schema, cut-off values, product price, physical topology and exact BIAN mappings.

## Accessibility requirements

Each band and authority has a text label and shape cue. Legal persons and accounts use stable identifiers or role labels, not colour alone. Exceptions use solid red labelled connectors or solid red labelled callout borders; dashed styling is reserved for asynchronous or dependency relationships. Minimum text size after placement is 12 pt on the spread.

## Source references

[CPMI-CORRESPONDENT-BANKING-2016], [BIAN-SERVICE-LANDSCAPE-14], Horizon Bank corporate, cash-management, payment, interface, control and resilience catalogues.

## Chapter placement and caption

Place immediately after the service-pattern bullet list under `## Cash management and liquidity services` and before the paragraph beginning `Collections and receivables services help identify incoming cash`.

Publication caption: `Figure FIG-43-01. Corporate banking and cash-management landscape. It connects corporate structure, mandate, accounts, cash services and payment execution while preserving the separate authorities for each.`

## Publication target

Two-page spread, 9.0 by 7.0 inches.

## Review criteria

- All ten corporate concepts, nine applications and four interfaces are visible with exact governed names where applicable.
- `HB-INT-039` and `HB-INT-072` use catalogue directions.
- No connector permits `HB-APP-047` to update `HB-APP-020` directly.
- At least seven exception paths and four governed gaps are labelled.
- Group, legal person, user, mandate, physical account and virtual account remain distinct.
- No text is below 12 pt after placement on the spread and no more than three connectors cross at one point.
