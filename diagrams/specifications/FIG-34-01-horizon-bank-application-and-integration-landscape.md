# FIG-34-01: Horizon Bank application and integration landscape

## Purpose

Show the logical application families that support the full bank, the integration responsibilities between them and the external ecosystems at the bank boundary, without presenting a vendor or deployment inventory.

## Audience

Enterprise, solution, application, integration, security and operations architects, plus application service owners.

## Question answered

Which application families and external ecosystems support the bank?

## Notation

- Notation: original Draw.io layered application and integration landscape.
- Editable source: `diagrams/source/drawio/FIG-34-01-horizon-bank-application-and-integration-landscape.drawio`.
- Publication export: `diagrams/exported/svg/FIG-34-01-horizon-bank-application-and-integration-landscape.svg`.
- Layout target: two-page landscape spread, maximum live area 10.0 inches wide by 7.0 inches high, with a 0.5 inch centre gutter free of critical content.

## Required elements

Use eleven explanatory family bands: `Channels`; `Journey and workflow`; `Party and customer`; `Product catalogue and pricing`; `Product processors`; `Transaction processors`; `Risk and control`; `Finance`; `Integration`; `Data and analytics`; and `Security and operations`. These are view groupings, not catalogue IDs.

Show these governed anchors with exact names, while directing readers to `applications.md` for the remaining records:

- Channels: `HB-APP-001 Public Banking Web`, `HB-APP-002 Retail Mobile Banking`, `HB-APP-006 Corporate Digital Banking`.
- Journey, party and product: `HB-APP-012 Customer Relationship Management`, `HB-APP-013 Enterprise Product Catalogue`, `HB-APP-014 Pricing and Fee Management`, `HB-APP-015 Party Master and Customer Information`, `HB-APP-016 Customer Onboarding Orchestrator`, `HB-APP-017 Know Your Customer Case Management`.
- Product and transaction processing: `HB-APP-020 Deposit Account Processing`, `HB-APP-027 Loan and Facility Servicing`, `HB-APP-034 Payment Orchestration`, `HB-APP-036 Settlement and Nostro Management`, `HB-APP-042 Card Processing and Clearing`, `HB-APP-048 Trade Finance Processing`, `HB-APP-051 Securities Processing`, `HB-APP-054 Treasury Trading and Position Management`.
- Risk, finance and control: `HB-APP-018 Name and Sanctions Screening`, `HB-APP-030 Credit Exposure Aggregation`, `HB-APP-058 Product Subledger Platform`, `HB-APP-059 General Ledger`, `HB-APP-060 Enterprise Reconciliation`, `HB-APP-062 Regulatory Reporting`, `HB-APP-065 Anti-Money Laundering Transaction Monitoring`.
- Shared integration and work: `HB-APP-070 Enterprise Document and Content Management`, `HB-APP-071 Enterprise Workflow Platform`, `HB-APP-075 API Management Platform`, `HB-APP-076 Enterprise Event Streaming Platform`, `HB-APP-077 Enterprise Messaging Platform`, `HB-APP-078 Managed File Transfer Platform`, `HB-APP-079 Enterprise Batch Scheduler`.
- Data, security and operations: `HB-APP-081 Enterprise Analytical Data Platform`, `HB-APP-082 Regulatory Data Platform`, `HB-APP-083 Metadata and Data Lineage Platform`, `HB-APP-085 Security Operations Platform`, `HB-APP-086 Enterprise Observability Platform`, `HB-APP-087 Information Technology Service Management`, `HB-APP-089 Secrets and Cryptographic Key Management`, `HB-APP-090 Resilience Orchestration and Recovery`.

Show all external classes in four labelled ecosystems:

- Payments and correspondent banking: `HB-EXT-001 High-Value Payment Network`, `HB-EXT-002 Retail Payment Clearing Network`, `HB-EXT-003 Immediate Payment Network`, `HB-EXT-004 Cross-Border Financial Messaging Network` and `HB-EXT-005 Correspondent Banking Connectivity`.
- Cards and merchant acceptance: `HB-EXT-006 Card Scheme Network` and `HB-EXT-007 Merchant Acceptance Connectivity`.
- Securities and markets: `HB-EXT-008 Securities Trading Venue Connectivity`, `HB-EXT-009 Securities Depository and Custody Connectivity` and `HB-EXT-010 Market and Reference Data Connectivity`.
- Identity, screening, credit, tax, regulatory, trade-finance and ecosystem connectivity: `HB-EXT-011 Identity Verification Connectivity`, `HB-EXT-012 Screening Data Connectivity`, `HB-EXT-013 Credit Information Connectivity`, `HB-EXT-014 Tax Authority Reporting Gateway`, `HB-EXT-015 Prudential and Conduct Reporting Gateway`, `HB-EXT-016 Trade Finance Messaging Network` and `HB-EXT-017 Open Banking and Ecosystem Connectivity`.

## Required relationships

- Channels `invoke or submit through` journey, party, product and transaction responsibilities. Direction follows the catalogue producer-to-consumer rule, not the reader's left-to-right journey assumption.
- Domain processors `exchange governed API, command, event, message, workflow, batch or file contracts through` the appropriate shared platform. Platforms do not own domain semantics.
- Product and transaction processors `produce accounting consequences for` finance responsibilities and `provide governed extracts to` data/reporting responsibilities.
- Risk and control applications `provide decisions, monitoring or case outcomes to` the applicable domain responsibility; they are not a single final approval layer.
- Security and operations `protect, observe and recover` the estate through explicit cross-cutting links.
- External classes connect only through a labelled interaction style and boundary. Do not add provider logos, memberships or unverified contracts.
- Every displayed `HB-APP-*` element carries its `Current` or `Target` architecture-state tag from `applications.md`. Use text and border style, not colour alone.

## Main flow or structure

Place channels at the top, journey/party/product beneath them, domain processors in the centre, risk and control to one side, finance/data beneath, and shared integration/security/operations as transverse bands. Put the external ecosystems around the bank boundary. Keep the centre gutter between major family blocks, never through an application label or external class.

## Alternative and exception flows

Show a repair path through `HB-APP-037 Payment Investigations and Exceptions`, `HB-APP-074 Enterprise Case Management` and `HB-APP-071 Enterprise Workflow Platform`. Show current-to-target coexistence through lifecycle tags and one labelled `transition adapter or managed coexistence` connector, without inventing an application record or retirement date.

## Scope

Enterprise logical application families, selected governed anchors, all external-network classes and integration-style orientation.

## Exclusions

- The complete 90-record application inventory, detailed interface catalogue, deployment topology or vendor products.
- Physical service, database, team or BIAN Service Domain equivalence.
- Unsupported legal-entity allocation, network membership, service level or target date.

## Accessibility requirements

Each family and external ecosystem has a text heading. Every anchor shows full ID and name plus a textual lifecycle tag. Integration styles use labelled lines and a legend; no style is conveyed only by colour or dashes. The centre gutter contains no critical content. Minimum final sizes are 14 pt for applications and family headings and 12 pt for connector labels and legend.

## Source references

- `[BCBS-OPERATIONAL-RESILIENCE-2021]`
- `[BIAN-SERVICE-LANDSCAPE-14]`
- `examples/horizon-bank/applications.md`, `interfaces.md`, `external-networks.md` and `legal-entities.md`.

## Chapter placement and publication caption

Place after the portfolio-index table and its explanatory paragraph in Chapter 34, section `The complete logical application estate`, and before `Classify application roles precisely`.

Publication caption: `Figure FIG-34-01. Horizon Bank application and integration landscape. It organises selected governed logical applications into whole-bank responsibility families, shows shared integration and operating concerns, and keeps all external-network classes inside the architecture boundary.`

## Review criteria

- All eleven family labels, every listed application anchor and all 17 external classes are present and exact.
- Lifecycle tags match `applications.md`; current and target remain distinguishable in greyscale.
- Finance, reconciliation, data, security, operations and external connectivity are not reduced to one support box.
- No connector implies that an integration platform owns business meaning or that an application equals a BIAN responsibility, deployable service, database or team.
- At 10.0 inches wide, all text remains at least 12 pt, no critical content enters the gutter, no label is clipped or overlaps another element, and no connector crosses more than two family boundaries without an explicit label.
