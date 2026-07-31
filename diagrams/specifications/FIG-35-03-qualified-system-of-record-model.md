# FIG-35-03: Qualified system-of-record model

## Purpose

Demonstrate why `system of record` is a qualified authority decision about information concept, purpose, lifecycle, legal entity and effective time, rather than a permanent label on one whole application.

## Audience

Data, application and governance stakeholders, system owners and architecture reviewers.

## Question answered

Why can authority vary by information concept, lifecycle stage and legal entity?

## Notation

- Notation: original PlantUML authority model.
- Editable source: `diagrams/source/plantuml/FIG-35-03-qualified-system-of-record-model.puml`.
- Publication export: `diagrams/exported/svg/FIG-35-03-qualified-system-of-record-model.svg`.
- Layout target: single page, maximum live area 4.5 inches wide by 7.0 inches high.

## Required elements

- Authority qualifiers: `Information concept`, `Purpose`, `Lifecycle stage`, `Legal entity`, `Effective time` and `Conditions`. These are model dimensions, not catalogue records.
- Legal-entity example: `HB-LE-02 Horizon Bank Country Bank`.
- Payment example: `HB-SOR-08 Payment Instruction and Processing Authority` with `HB-APP-033 Payment Initiation Service` before acceptance and `HB-APP-034 Payment Orchestration` for governed execution status; `HB-SOR-09 Settlement and Correspondent Position Authority` with `HB-APP-036 Settlement and Nostro Management` and `HB-APP-038 Correspondent Banking Management`.
- Reconciliation example: `HB-SOR-22 Reconciliation Break Authority` with `HB-APP-060 Enterprise Reconciliation`.
- Reporting example: `HB-SOR-24 Regulatory Return Authority` with `HB-APP-062 Regulatory Reporting`, and `HB-APP-082 Regulatory Data Platform` as a governed dataset-preparation responsibility.
- Accounting example: `HB-SOR-04 General Ledger Authority` with `HB-APP-059 General Ledger` for authorised legal-entity journals and balances.

## Required relationships

- The qualifier set `defines the scope of` every authority record.
- Under `HB-SOR-08`, authority `moves from` `HB-APP-033` before acceptance `to` `HB-APP-034` for execution status. Under `HB-SOR-09`, settlement and correspondent-position authority is separate and `is supported by` `HB-APP-036` and `HB-APP-038` under their stated conditions.
- `HB-APP-060` `owns comparison result, break state, assignment and evidence under` `HB-SOR-22`, but `must request authorised correction from` the relevant source authority.
- `HB-APP-082` `prepares a governed regulatory dataset for` `HB-APP-062`; `HB-APP-062` `owns the authorised submitted return version under` `HB-SOR-24`. Neither replaces underlying source authorities.
- `HB-APP-059` `holds authorised journals and balances for` the applicable legal entity under `HB-SOR-04`; show `HB-LE-02` as the illustrative legal-entity qualifier, not as a universal scope.

## Main flow or structure

Place the six authority qualifiers at the top as a reusable decision frame. Beneath it, use four compact examples: payment lifecycle, reconciliation break, regulatory return and legal-entity ledger. Each example shows `concept and scope -> authority record -> responsible application -> explicit non-authority boundary`.

## Alternative and exception flows

Show two conflict conditions: `overlap: two applications claim the same concept, purpose, legal entity and effective time` and `gap: no authorised responsibility can establish the fact`. Route both to `governance decision required`; do not invent a decision body or resolution time.

## Scope

Conceptual authority qualification using four governed Horizon Bank examples.

## Exclusions

- Attribute-level assignments, database schemas, country variants, physical storage or a complete view of all 25 authority records.
- A claim that source record, working copy, consolidated view or analytical publication is automatically authoritative.
- An assertion that `HB-LE-02` is the only legal entity relevant to the bank.

## Accessibility requirements

Each example uses the same labelled structure. Authority records and non-authority boundaries use different shapes and explicit text. Conflict and gap conditions use words and a heavy border rather than red alone. Minimum final sizes are 14 pt for record labels and 12 pt for qualifier and relationship text. Accessibility text must describe all four examples and both conflict conditions.

## Source references

- `[BCBS-239]`
- `examples/horizon-bank/systems-of-record.md`, `applications.md` and `legal-entities.md`.

## Chapter placement and publication caption

Place after the final paragraph in Chapter 35, section `Source, authoritative record and consolidated view`, and before `Identifiers, time and provenance`.

Publication caption: `Figure FIG-35-03. Qualified system-of-record model. It shows how payment, reconciliation, reporting and ledger authority varies by concept, purpose, lifecycle, legal entity and effective time, and how overlap or missing authority becomes a governance issue.`

## Review criteria

- All six qualifiers and four governed examples are present with exact IDs and names.
- Payment authority visibly changes by lifecycle, while settlement authority remains separately qualified.
- Reconciliation and reporting responsibilities do not gain authority over underlying operational facts.
- `HB-LE-02` is visibly illustrative, not universal.
- At 4.5 inches wide, all text remains at least 12 pt, the four examples align, no relationship label overlaps, and conflict/gap routes remain identifiable without colour.
