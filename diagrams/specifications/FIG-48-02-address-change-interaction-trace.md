# FIG-48-02: Address-change interaction trace

## Purpose

Trace a mobile address-change request through authentication, work coordination, party authority, downstream product notification and customer communication while making every uncatalogued contract visible as a gap.

## Audience

Channel, customer identity, application, data, integration, operations and architecture stakeholders.

## Question answered

How does one customer request traverse identity, workflow, party, product and communication responsibilities without reversing or inventing governed interfaces?

## Notation

PlantUML sequence diagram using `diagrams/styles/part-v-plantuml-style.puml`.

- Editable source: `diagrams/source/plantuml/FIG-48-02-address-change-interaction-trace.puml`
- Publication export: `diagrams/exported/svg/FIG-48-02-address-change-interaction-trace.svg`

## Required elements

`Customer`; `HB-APP-002 Retail Mobile Banking`; `HB-APP-008 Customer Identity and Access Management`; `HB-APP-071 Enterprise Workflow Platform`; `HB-APP-015 Party Master and Customer Information`; `HB-APP-076 Enterprise Event Streaming Platform`; `Representative product applications`; `HB-APP-022 Statement and Correspondence Management`; `HB-APP-073 Notification and Communications Hub`; `HB-APP-004 Contact Centre Workbench`.

The product-applications lifeline is a labelled contextual grouping, not a governed application ID. Show `HB-SOR-01 Party Identity Authority` as an information store attached to `HB-APP-015`.

## Required relationships

1. Customer -> `HB-APP-002`: `Request address change`.
2. `HB-APP-008` -> `HB-APP-002`: `HB-INT-002 Mobile Customer Authentication`, exactly preserving producer-to-consumer catalogue direction; use a note to explain that the visible API call may be initiated by the channel while the governed interface describes the provided authentication decision.
3. `HB-APP-002` -> `HB-APP-071`: `Catalogue gap: authorised address-change work request (no HB-INT ID)`.
4. `HB-APP-071` -> `HB-APP-015`: `Catalogue gap: validated party-change command (no HB-INT ID)`.
5. `HB-APP-015` -> `HB-SOR-01`: `Apply governed address and provenance`.
6. `HB-APP-015` -> `HB-APP-076`: `HB-INT-021 Party Master Change Event`, exactly preserving producer-to-consumer direction.
7. `HB-APP-076` --> representative product applications: `Catalogue gap: authorised subscriptions and replay policy`; do not claim a registered consumer.
8. `HB-APP-015` or the responsible service -> `HB-APP-022`: `Catalogue gap: authorised correspondence request (no HB-INT ID)`; show the responsible producer as unresolved rather than selecting one.
9. `HB-APP-022` -> `HB-APP-073`: `HB-INT-052 Customer Communication Request`.
10. `HB-APP-073` --> `HB-APP-004`: `HB-INT-094 Communication Delivery Event`.
11. `HB-APP-004` --> Customer: `Assisted follow-up if delivery fails`.

## Main flow or structure

The main path authenticates, validates, updates the party authority, publishes the governed fact and requests communication.

## Alternative and exception flows

Use `alt` fragments for `Authentication or authorisation fails`, `Validation fails`, and `Communication delivery fails`. Failure branches must return an explicit customer-safe status and must not publish `HB-INT-021`. Use a `par` fragment only after the party update for downstream product notification and correspondence, showing that neither branch authorises the original change.

## Scope

Scope is a logical interaction trace.

## Exclusions

Exclude address validation vendors, country-specific address rules, screen detail, concrete event consumers, physical protocols and any use of `HB-INT-021` in reverse. Do not reuse `HB-INT-052` with a different producer or claim that `HB-APP-071` owns party data.

## Accessibility requirements

Number messages 1 to 11. Catalogue gaps use the word `Gap` and a distinct heavy border or note, not colour alone. Dashed arrows mean asynchronous event or later status and are defined in the legend. Text is at least 14 pt for lifelines and 12 pt for messages and notes.

## Source references

- `[NIST-DIGITAL-IDENTITY-800-63-4]`
- `examples/horizon-bank/applications.md`
- `examples/horizon-bank/interfaces.md`
- `examples/horizon-bank/systems-of-record.md`

## Chapter placement and publication caption

Place immediately after the numbered steps in `### Worked trace: mobile address change`, before `## Accounting and settlement boundary`.

`Figure FIG-48-02. Address-change interaction trace across mobile identity, workflow, party authority, product notification and communications. The trace preserves registered interface directions and labels three missing contracts plus unresolved event subscriptions as catalogue gaps rather than inventing them.`

## Page target

Single-page portrait, maximum live area 4.5 by 7.0 inches.

## Review criteria

- All required lifelines, `HB-SOR-01` and messages 1 to 11 appear in the stated order.
- `HB-INT-002`, `HB-INT-021`, `HB-INT-052` and `HB-INT-094` preserve their exact registered producer-to-consumer directions.
- No `HB-INT` identifier is assigned to the mobile-to-workflow, workflow-to-party, event-subscription or correspondence-request gaps.
- No party-change event is published on either failure branch.
- At most ten lifelines are used, no message label overlaps another arrow, and all text meets the size minima.
- The figure and caption state that product notification and correspondence do not transfer party authority.
