# FIG-37-02: Onboarding interaction and information authority

## Purpose

Trace the principal onboarding interactions while making the authority for prospect, party, due-diligence, credential, document and communication records explicit.

## Audience

Application, data, control, integration and business stakeholders.

## Question answered

Which applications, decisions, records and controls participate in onboarding?

## Notation

PlantUML sequence diagram using `diagrams/styles/part-v-plantuml-style.puml` after author approval. Editable source: `diagrams/source/plantuml/FIG-37-02-onboarding-interaction-information-authority.puml`. Publication export: `diagrams/exported/svg/FIG-37-02-onboarding-interaction-information-authority.svg`.

## Required elements

- Participants: `HB-APP-001 Public Banking Web`, `HB-APP-012 Customer Relationship Management`, `HB-APP-016 Customer Onboarding Orchestrator`, `HB-APP-015 Party Master and Customer Information`, `HB-APP-017 Know Your Customer Case Management`, `HB-APP-018 Name and Sanctions Screening`, `HB-APP-071 Enterprise Workflow Platform`, `HB-APP-067 Financial Crime Investigation Case Management`, `HB-APP-070 Enterprise Document and Content Management`, `HB-APP-008 Customer Identity and Access Management`, and `HB-APP-073 Notification and Communications Hub`.
- Interfaces `HB-INT-001 Public Lead Capture`, `HB-INT-020 Onboarded Party Establishment`, `HB-INT-022 Screening Decision for Due Diligence`, `HB-INT-057 Onboarding Workflow Handoff`, and `HB-INT-058 Due-Diligence Investigation Handoff`.
- Information domains `HB-DATA-01 Party and Customer`, `HB-DATA-02 Product and Agreement`, `HB-DATA-06 Case, Document and Evidence`; authorities `HB-SOR-01 Party Identity Authority` and the explicitly labelled application authorities for onboarding case, due-diligence decision, credential and document evidence.
- Controls `HB-CTRL-01 Customer Due-Diligence Review`, `HB-CTRL-05 Party Identity Resolution and Duplicate Review`, `HB-CTRL-06 Consent, Mandate and Entitlement Enforcement`, and `HB-CTRL-36 Privacy, Retention and Legal-Hold Enforcement`.

## Required relationships

Show public lead capture before onboarding. Show screening as a result supplied by `HB-APP-018` to `HB-APP-017`, not as the final relationship decision. Show workflow assignment from `HB-APP-071` to `HB-APP-016`. Show the optional investigation hand-off from `HB-APP-017` to `HB-APP-067`. Only after approval may `HB-APP-016` issue `HB-INT-020` to establish or link the party. Annotate authority at the activation point for each participant rather than using one global `system of record` label.

## Main flow or structure

Use grouped sequence sections: `Capture`, `Resolve and assess`, `Authorised decision`, and `Establish and communicate`. A bottom authority band lists the record governed by each relevant application.

## Alternative and exception flows

Use `alt` fragments for existing party or possible duplicate, screening referral, approval or refusal, and failure to establish the party after approval. Show retry of `HB-INT-020` as idempotent by business key. Mark the absence of a governed return interface from specialist investigation as a catalogue gap, without inventing one.

## Scope

Scope is one onboarding interaction path for `HB-SCN-01`.

## Exclusions

Exclude screen design, full BPMN human workflow, detailed due-diligence rules, product opening, physical protocols, credentials or document payloads, exact BIAN mappings and jurisdiction-specific obligations.

## Accessibility requirements

Use visible `<<business>>`, `<<application>>`, `<<control>>`, `<<information>>` and `<<exception>>` labels. All messages show direction, interface ID where governed, and a short verb phrase. Use notes as well as colour for authority. Use solid red labelled connectors or solid red labelled callout borders for exceptions. Minimum text size after placement is 12 pt on the spread; no participant label may wrap beyond three lines.

## Source references

[FATF-RECOMMENDATIONS-2025], [BIAN-SERVICE-LANDSCAPE-14], Horizon Bank application, interface, data, authority and control catalogues.

## Chapter placement and caption

Place immediately after the fenced interaction path under `## Interaction path and interface catalogue` and before the paragraph beginning `The arrow does not mean each step succeeds immediately.`

Publication caption: `Figure FIG-37-02. Onboarding interaction and information authority. It separates orchestration, party identity, due-diligence decisions, evidence and credentials while showing the governed hand-offs and referral path.`

## Publication target

Two-page spread, 9.0 by 7.0 inches.

## Review criteria

- All eleven participants appear once and in lifecycle order.
- Every governed interface shown has the catalogue producer and consumer direction.
- `HB-APP-015`, `HB-APP-017`, `HB-APP-008` and `HB-APP-070` have distinct authority annotations.
- At least four alternative or exception outcomes are visible.
- No arrow is labelled only `integrates with` and no BIAN equivalence appears.
- No clipping, overlap or text below 12 pt after placement occurs on the spread.
