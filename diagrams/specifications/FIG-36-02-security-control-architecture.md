# FIG-36-02: Security control architecture

## Purpose

Show how preventive, detective, responsive and recovery controls surround bank operations across identity, domain processing, technology, observability and external boundaries.

## Audience

Security, risk, technology, operations and domain stakeholders, control owners and architecture reviewers.

## Question answered

How do preventive, detective, responsive and recovery controls surround bank operations?

## Notation

- Notation: original Draw.io security control architecture.
- Editable source: `diagrams/source/drawio/FIG-36-02-security-control-architecture.drawio`.
- Publication export: `diagrams/exported/svg/FIG-36-02-security-control-architecture.svg`.
- Layout target: two-page landscape spread, maximum live area 10.0 inches wide by 7.0 inches high, with a 0.5 inch centre gutter free of critical content.

## Required elements

Place `Bank operations` at the centre as an explanatory scope, anchored by `HB-CRIT-02 Make a Time-Critical Payment` and `HB-CRIT-18 Contain and Recover from a Material Cyber Incident`.

Use these exact controls:

- Domain and access controls: `HB-CTRL-02 Transaction Screening and Referral`, `HB-CTRL-06 Consent, Mandate and Entitlement Enforcement`, `HB-CTRL-14 Payment Instruction, Entitlement and Funds Validation`, `HB-CTRL-15 Payment Duplicate and Idempotency Control` and `HB-CTRL-16 Payment Clearing, Settlement and Nostro Break Control`.
- Shared controls: `HB-CTRL-36 Privacy, Retention and Legal-Hold Enforcement`, `HB-CTRL-37 Workforce and Privileged Access Governance`, `HB-CTRL-38 Security Monitoring and Incident Response`, `HB-CTRL-39 Technology Change and Release Control`, `HB-CTRL-40 Backup, Restore and Recovery Test` and `HB-CTRL-41 Supplier and Outsourcing Due Diligence`.

Use supporting responsibilities: `HB-APP-008 Customer Identity and Access Management`, `HB-APP-010 Customer Entitlement and Mandate Service`, `HB-APP-011 Workforce Identity Governance`, `HB-APP-018 Name and Sanctions Screening`, `HB-APP-034 Payment Orchestration`, `HB-APP-036 Settlement and Nostro Management`, `HB-APP-037 Payment Investigations and Exceptions`, `HB-APP-085 Security Operations Platform`, `HB-APP-086 Enterprise Observability Platform`, `HB-APP-087 Information Technology Service Management`, `HB-APP-088 Configuration and Service Inventory`, `HB-APP-089 Secrets and Cryptographic Key Management`, `HB-APP-090 Resilience Orchestration and Recovery` and `HB-APP-073 Notification and Communications Hub`.

The labels `Prevent`, `Detect`, `Respond` and `Recover and learn` are explanatory control lenses, not stored catalogue types. Show the catalogue control-type wording beside each control where available, and allow one control to appear across more than one lens without duplicating its governed identity.

## Required relationships

- Preventive controls `constrain access, change, data use, supplier dependency and payment execution before or during action`.
- Detective controls `observe screening, payment state, security telemetry, reconciliation and recovery-test evidence`.
- `HB-APP-086` emits `HB-INT-096 Security-Relevant Observability Event` to `HB-APP-085` and `HB-INT-098 Operational Alert to Incident` to `HB-APP-087`.
- `HB-CTRL-38` `governs detection, triage, containment, recovery and evidence`, supported by security and service-management responsibilities.
- `HB-APP-090` sends `HB-INT-099 Recovery Workflow Handoff` to `HB-APP-087` under recovery governance; `HB-CTRL-40` requires protected copies, restore testing, reconciliation and failback evidence.
- Identity, access authorisation and business approval are three separately labelled decisions. Customer, workforce, service/machine and privileged identities use distinct paths.
- External and supplier dependencies sit outside a dashed trust boundary and connect through explicit identity, purpose, information classification, monitoring and failure labels.

## Main flow or structure

Use concentric or surrounding control zones around the central bank-operation scope: `Prevent`, `Detect`, `Respond`, `Recover and learn`. Place identity and trust boundaries on the left, domain operations in the centre, security/observability/service-management on the right and recovery/supplier controls below. Keep the centre gutter between the operational centre and security/operating responsibilities.

## Alternative and exception flows

Show a security-detection path through triage and containment, a false-positive or benign-disposition return, a material-incident branch into recovery, and a failed-restore or unresolved-reconciliation branch that prevents closure. Do not provide exploit steps or numerical thresholds.

## Scope

Conceptual security control architecture around representative Horizon Bank operations.

## Exclusions

- A complete control catalogue, threat model, network topology, product configuration, exploit detail or formal NIST control mapping.
- Evidence that any proposed or unverified control operates effectively.
- Jurisdiction-specific security obligations, provider contracts or quantitative recovery targets.

## Accessibility requirements

Every zone, trust boundary, control and identity path has a text label. Controls retain their full ID and name. Repeated appearance across lenses uses a reference marker reading `same governed control`, not duplicated identities. Solid, dashed and dotted lines have one defined meaning each. The centre gutter contains no control ID, identity decision, arrowhead or legend key. Minimum final text is 14 pt for controls and zones and 12 pt for relationships and notes.

## Source references

- `[NIST-CSF-2.0]`
- `[NIST-SP-800-207]`
- `[BCBS-OPERATIONAL-RESILIENCE-2021]`
- `[OPENTELEMETRY-DOCS-2026]`
- `examples/horizon-bank/controls.md`, `applications.md`, `interfaces.md` and `critical-operations.md`.

## Chapter placement and publication caption

Place after the final paragraph in Chapter 36, section `Protect different interaction styles`, and before `Secure delivery and change`.

Publication caption: `Figure FIG-36-02. Security control architecture. It surrounds representative bank operations with preventive, detective, responsive and recovery control lenses while keeping identity decisions, domain controls, security platforms, operating evidence and supplier boundaries distinct.`

## Review criteria

- All eleven listed controls and all supporting applications are present with exact IDs and names.
- Control lenses are labelled as explanatory; catalogue control types are not silently rewritten.
- Authentication, access authorisation and business approval remain separate, as do customer, workforce, service and privileged identity paths.
- Detection can lead to benign disposition, contained incident or recovery, and failed restore/reconciliation prevents closure.
- At 10.0 inches wide, all text remains at least 12 pt, no critical content enters the gutter, no control label is clipped or duplicated as a new identity, and no connector crosses more than two zone boundaries without a label.
