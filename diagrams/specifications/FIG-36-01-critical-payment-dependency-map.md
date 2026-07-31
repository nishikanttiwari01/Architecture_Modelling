# FIG-36-01: Critical-payment dependency map

## Purpose

Trace the end-to-end dependencies that must continue, degrade safely or recover for Horizon Bank to make a time-critical payment, including people, decisions, applications, data, controls, external networks, technology and repair.

## Audience

Business, technology, security, resilience and operations stakeholders, application service owners and control reviewers.

## Question answered

What must continue or recover for a time-critical payment?

## Notation

- Notation: original PlantUML critical-operation dependency view.
- Editable source: `diagrams/source/plantuml/FIG-36-01-critical-payment-dependency-map.puml`.
- Publication export: `diagrams/exported/svg/FIG-36-01-critical-payment-dependency-map.svg`.
- Layout target: two-page multi-panel landscape spread, maximum live area 10.0 inches wide by 7.0 inches high, with a 0.5 inch centre gutter free of critical content.

## Required elements

Use six visible categories. Keep the listed IDs visible and refer omitted governed detail to Chapter 36 and the catalogues named under `Source references`.

1. **Outcome:** `HB-CRIT-02 Make a Time-Critical Payment` and the unnumbered external actor `Customer or authorised corporate user`.
2. **Principal applications and interfaces:** `HB-APP-006 Corporate Digital Banking` consumes `HB-INT-025 Corporate Payment Initiation` from `HB-APP-033 Payment Initiation Service`; `HB-APP-033` sends `HB-INT-036 Accepted Payment Command` to `HB-APP-034 Payment Orchestration`; `HB-APP-034` consumes `HB-INT-015 Payment Entitlement Decision` from `HB-APP-010 Customer Entitlement and Mandate Service`, `HB-INT-026 Transaction Sanctions Screening` from `HB-APP-018 Name and Sanctions Screening`, and `HB-INT-027 Funds and Account Control` from `HB-APP-020 Deposit Account Processing`; `HB-APP-034` sends `HB-INT-037 Payment Clearing Instruction` to `HB-APP-035 Payment Routing and Clearing`; settlement is represented by `HB-APP-036 Settlement and Nostro Management`. The clearing-to-settlement hand-off is labelled `governed interface pending`, without an invented identifier.
3. **People and decisions:** `HB-ORG-28 Payment and Card Operations`, `HB-ORG-14 Compliance, Financial Crime and Conduct`, `HB-ORG-05 Finance and Treasury` and `HB-ORG-06 Technology, Data and Cyber Security`.
4. **Information, authority, controls and reconciliation:** `HB-DATA-08 Payments, Clearing and Settlement`, `HB-SOR-08 Payment Instruction and Processing Authority`, `HB-SOR-09 Settlement and Correspondent Position Authority`, `HB-CTRL-14 Payment Instruction, Entitlement and Funds Validation`, `HB-CTRL-15 Payment Duplicate and Idempotency Control`, `HB-CTRL-16 Payment Clearing, Settlement and Nostro Break Control`, `HB-REC-012 Payment Instruction to Processing Status` and `HB-REC-014 Settlement Account and Payment Ledger`.
5. **Technology and operation:** `HB-TECH-009 Payments Processing Classification`, `HB-TECH-027 Cybersecurity and Secrets Control-Plane Classification`, `HB-TECH-028 Observability and Service Operations Classification`, `HB-TECH-030 Backup, Recovery and Continuity Services Classification`, `HB-APP-086 Enterprise Observability Platform` and `HB-APP-090 Resilience Orchestration and Recovery`.
6. **Third-party and external-network dependency:** one illustrative route through `HB-EXT-001 High-Value Payment Network`, explicitly labelled `illustrative route; the applicable network depends on payment type and route`.

Add a visible note: `Omitted channel variants, foreign-exchange, liquidity, communication, detailed controls, reconciliations, technology classes and alternative external routes remain governed in Chapter 36 and the Horizon Bank catalogues.`

## Required relationships

- The actor `initiates` the outcome through `HB-APP-006`; the principal application path follows the exact interface directions listed under `Required elements`.
- `HB-ORG-28` `owns payment execution and repair decisions`; `HB-ORG-14` `owns referred screening decisions`; `HB-ORG-05` `owns liquidity and settlement-position decisions`; `HB-ORG-06` `owns technology and cyber restoration responsibilities`.
- `HB-SOR-08` `qualifies instruction and processing authority before settlement`; `HB-SOR-09` `qualifies settlement and correspondent-position authority`.
- The three listed controls `govern validation, duplicate protection and settlement-break handling`; the two listed reconciliations `provide completion and safe-restart evidence`.
- Technology classifications `classify consequence and recovery concern for` the principal flow. `HB-APP-086` `provides actionable service evidence to` operations and `HB-APP-090` `coordinates dependency-aware recovery`.
- `HB-APP-035` `exchanges a released instruction with` `HB-EXT-001` on the illustrative route; the external network does not become a Horizon Bank application or authority.
- Connect each grouped dependency panel to one labelled anchor on the outcome/flow panel. Do not draw element-to-element connectors across panels.

## Main flow or structure

Use an explicit two-page multi-panel spread.

- Left page: a large `Outcome and principal flow` panel containing `HB-CRIT-02`, the external actor and the single corporate high-value-payment application path. Keep the main path top to bottom or left to right with no connector crossings.
- Right page: four grouped panels titled `People and decisions`, `Information, authority, controls and reconciliation`, `Technology and operation`, and `Third-party and external-network dependency`.
- The `Applications and interfaces` category is the principal flow on the left page. Together with the outcome and four right-page groups, all six required categories remain explicit.
- Reserve the 0.5 inch centre gutter for background and short unlabelled connector segments only. No ID, arrowhead, decision, callout or legend key may enter it.
- Put the omitted-detail note and catalogue references in a footer spanning the right page, not inside the principal flow.

## Alternative and exception flows

Use a concise five-callout strip below the panels. Each callout contains condition, owner, safe response and closure evidence.

1. `Channel unavailable`: payment operations directs an authorised alternative channel or restricts new instructions; authentication and entitlement evidence remains mandatory.
2. `Screening referral`: financial-crime operations holds the instruction for disposition; screening is not bypassed and the decision evidence is retained.
3. `Clearing network outage`: payment and settlement operations stop or use an authorised route where one is governed; clearing acknowledgement and reconciliation are required.
4. `Posting or settlement delayed`: settlement and finance owners withhold final status, repair the difference and require `HB-REC-014` evidence.
5. `Manual investigation and repair`: payment operations uses owned repair work, preserves the payment identifier and duplicate control, and requires `HB-REC-012` and `HB-REC-014` before closure.

The callouts are not separate end-to-end flows and must not add connectors through the dependency panels.

## Scope

One illustrative corporate high-value-payment path and representative dependencies for `HB-CRIT-02`.

## Exclusions

- Physical topology, suppliers, facilities, regions, node counts, numerical impact tolerance, RTO, RPO, capacity or availability.
- Channel variants, foreign-exchange detail, complete liquidity and communication flows, the full control and reconciliation set, alternative external routes and the complete technology-classification set. These remain in Chapter 36 and the governed catalogues.
- A claim that the illustrative high-value route applies to every payment.
- BIAN mapping, vendor product or deployable-service equivalence.

## Accessibility requirements

Every panel has a text heading and boundary. All relationships use verbs, and the external dependency states that it is an illustrative route. Exceptions use explicit words and a heavy border. Minimum final size is 12 pt for every visible ID, relationship, callout and note, with 14 pt minimum for panel headings. Accessibility text must enumerate the six categories, read the principal path in order, identify the representative nature of the dependencies and reproduce the five degraded-mode callouts.

## Source references

- `[BCBS-OPERATIONAL-RESILIENCE-2021]`
- `[NIST-CSF-2.0]`
- `examples/horizon-bank/critical-operations.md`, `organisation-and-roles.md`, `applications.md`, `interfaces.md`, `external-networks.md`, `data-domains.md`, `systems-of-record.md`, `controls.md`, `reconciliations.md` and `technology-resilience.md`.

## Chapter placement and publication caption

Place after the final paragraph in Chapter 36, section `Worked dependency map: a time-critical payment`, subsection `Technology and operating dependencies`, and before `Worked recovery: payment service after cyber disruption`.

Publication caption: `Figure FIG-36-01. Critical-payment dependency map. This two-page multi-panel view follows one representative corporate high-value-payment path, groups its principal people, information, control, technology and external dependencies, and summarises five governed degraded modes; Chapter 36 and the catalogues retain the omitted detail.`

## Review criteria

- The outcome and all six categories are explicit: outcome, applications/interfaces, people/decisions, information/authority/controls/reconciliation, technology/operation and third-party/external network.
- The visible governed set is limited to the records under `Required elements`; no wildcard, range or invented identifier appears.
- Interface directions, authority transitions and the illustrative `HB-EXT-001` route agree with the catalogues.
- All five degraded-mode callouts have an owner, safe response and reconciliation or evidence condition.
- Technology classifications are not drawn as runtime nodes and no quantitative value is invented.
- At 10.0 inches wide, all visible text remains at least 12 pt, no critical content enters the 0.5 inch gutter, the principal path has zero connector crossings, no more than one connector crossing occurs across the complete spread, and no panel, callout, label or arrowhead overlaps or clips.
