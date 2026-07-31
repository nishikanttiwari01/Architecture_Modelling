# FIG-48-01: Omnichannel and shared-services landscape

## Purpose

Show how customer and colleague channels reuse identity, communications, documents, workflow, rules and case capabilities while product domains retain their own decisions and authoritative records.

## Audience

Channel, customer-service, operations, application, security and enterprise architecture stakeholders.

## Question answered

How do channels, communications, documents, workflow, cases and shared services support product domains without becoming a new monolith?

## Notation

Original Draw.io application landscape with nested labelled zones and directional interaction types.

- Editable source: `diagrams/source/drawio/FIG-48-01-omnichannel-shared-services-landscape.drawio`
- Publication export: `diagrams/exported/svg/FIG-48-01-omnichannel-shared-services-landscape.svg`

## Required elements

- Channel zone: `HB-APP-001 Public Banking Web`; `HB-APP-002 Retail Mobile Banking`; `HB-APP-003 Branch Service Workbench`; `HB-APP-004 Contact Centre Workbench`; `HB-APP-005 Relationship Manager Workbench`; `HB-APP-006 Corporate Digital Banking`; `HB-APP-007 Partner and Open Banking Portal`.
- Identity and permission zone: `HB-APP-008 Customer Identity and Access Management`; `HB-APP-009 Consent and Privacy Preference Service`; `HB-APP-010 Customer Entitlement and Mandate Service`; `HB-APP-011 Workforce Identity Governance`.
- Shared interaction and work zone: `HB-APP-070 Enterprise Document and Content Management`; `HB-APP-071 Enterprise Workflow Platform`; `HB-APP-072 Enterprise Business Rules Platform`; `HB-APP-073 Notification and Communications Hub`; `HB-APP-074 Enterprise Case Management`.
- Specialist service zone: `HB-APP-019 Customer Service Management`; `HB-APP-022 Statement and Correspondence Management`; `HB-APP-017 Know Your Customer Case Management`; `HB-APP-044 Card Disputes and Chargebacks`; `HB-APP-067 Financial Crime Investigation Case Management`; `HB-APP-068 Internal Audit Management`; `HB-APP-069 Legal Matter and Obligation Management`.
- Product-domain boundary labelled `Product applications remain authoritative`, with representative references `Deposit`, `Credit`, `Payments`, `Cards`, `Trade finance` and `Wealth` but no invented application aggregation box.

## Required relationships

- Channels **authenticate through** `HB-APP-008`, colleagues **use governed access through** `HB-APP-011`, and protected actions **obtain entitlement or mandate decisions from** `HB-APP-010`.
- `HB-APP-070` **provides** `HB-INT-092 Workflow Document Service` to `HB-APP-071` (producer-to-consumer direction must be preserved).
- `HB-APP-071` **provides** `HB-INT-060 Customer Service Workflow` to `HB-APP-019`.
- `HB-APP-074` **provides** `HB-INT-053 Service Case Exchange` to `HB-APP-019`; annotate that its catalogue gap says case-ownership direction remains pending.
- `HB-APP-022` **sends** `HB-INT-052 Customer Communication Request` to `HB-APP-073`; `HB-APP-073` **publishes** `HB-INT-094 Communication Delivery Event` to `HB-APP-004`.
- `HB-APP-069` **sends** `HB-INT-055 Legal Document Hold` to `HB-APP-070`.
- Shared applications **coordinate, store, execute or deliver for** product and specialist domains; they do not own product agreements, transactions, specialist findings or legal decisions.

## Main flow or structure

Read left to right: people and external partners, channel applications, identity and permission services, shared interaction/work services, specialist and product domains. Use a solid heavy product-authority boundary and a dashed external-partner boundary. Place an explicit note across the shared zone: `Shared capability does not transfer domain authority`.

## Alternative and exception flows

Show assisted-channel fallback from mobile to branch or contact centre, failed communication returning via `HB-INT-094`, and specialist-case retention where secrecy or independence prevents migration to `HB-APP-074`. Show missing catalogue contracts as labelled gap callouts, not invented arrows with IDs.

## Scope

Scope is logical application responsibility.

## Exclusions

Exclude screens, journey sequence, deployment topology, provider inventory, protocol endpoints, target dates and any implication that shared workflow, rules or case platforms are authoritative for every domain.

## Accessibility requirements

Zones require text headings and different border styles. Each application shows its exact ID and name. Interaction types are written on arrows. Main text is at least 14 pt and legend text 12 pt. The landscape must remain interpretable in greyscale.

## Source references

- `[NIST-DIGITAL-IDENTITY-800-63-4]`
- `[W3C-WCAG-2.2]`
- `examples/horizon-bank/applications.md`
- `examples/horizon-bank/interfaces.md`
- `examples/horizon-bank/systems-of-record.md`

## Chapter placement and publication caption

Place after the factor list in `## Shared platform selection`, before `## Information and integration`.

`Figure FIG-48-01. Horizon Bank omnichannel and shared-services landscape. Channels reuse identity, communications, documents, workflow, rules and case capabilities, while product and specialist applications retain their own decision and record authority.`

## Page target

Two-page landscape spread, maximum live area 10.0 by 7.0 inches, with a 0.5-inch central no-critical-content band.

## Review criteria

- All 28 governed application IDs listed above appear exactly once.
- The five catalogue-backed interaction directions are correct and visibly labelled.
- The product-authority and specialist-case boundaries are explicit; no shared platform is labelled a universal source of truth.
- Missing contracts use `Catalogue gap` callouts and no fabricated `HB-INT-*` identifier.
- Maximum eight connector crossings, none across the central gutter or through an application label.
- No clipping or overlap; all labels meet the declared size minima and remain legible in greyscale.
