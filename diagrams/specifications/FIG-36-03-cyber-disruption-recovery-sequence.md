# FIG-36-03: Cyber-disruption recovery sequence

## Purpose

Show how Horizon Bank detects, contains and recovers payment service after a material cyber disruption, including accountable business decisions, identity and key recovery, dependency activation, reconciliation, communication, failback and retained evidence.

## Audience

Resilience, security, operations and business stakeholders, payment and technology service owners, and control reviewers.

## Question answered

How does the bank contain, recover, reconcile and communicate after disruption?

## Notation

- Notation: original PlantUML sequence diagram.
- Editable source: `diagrams/source/plantuml/FIG-36-03-cyber-disruption-recovery-sequence.puml`.
- Publication export: `diagrams/exported/svg/FIG-36-03-cyber-disruption-recovery-sequence.svg`.
- Layout target: single page, maximum live area 4.5 inches wide by 7.0 inches high.

## Required elements

- Scenario and outcomes: `HB-SCN-19 Recover Payment Service after Cyber Disruption`, `HB-CRIT-02 Make a Time-Critical Payment`, `HB-CRIT-18 Contain and Recover from a Material Cyber Incident` and `HB-CRIT-19 Coordinate Enterprise Service Recovery`.
- Applications: `HB-APP-034 Payment Orchestration`, `HB-APP-085 Security Operations Platform`, `HB-APP-086 Enterprise Observability Platform`, `HB-APP-087 Information Technology Service Management`, `HB-APP-088 Configuration and Service Inventory`, `HB-APP-089 Secrets and Cryptographic Key Management`, `HB-APP-090 Resilience Orchestration and Recovery`, `HB-APP-073 Notification and Communications Hub`, plus the payment, settlement, account and finance owners represented as a grouped business participant.
- Interfaces: `HB-INT-096 Security-Relevant Observability Event`, `HB-INT-098 Operational Alert to Incident` and `HB-INT-099 Recovery Workflow Handoff`.
- Controls: `HB-CTRL-38 Security Monitoring and Incident Response` and `HB-CTRL-40 Backup, Restore and Recovery Test`.
- Reconciliations: `HB-REC-012 Payment Instruction to Processing Status`, `HB-REC-013 Payment Clearing Submission and Response`, `HB-REC-014 Settlement Account and Payment Ledger`, `HB-REC-015 Correspondent Cash and Nostro` and `HB-REC-016 Foreign-Exchange Trade and Settlement` when applicable.
- Technology classifications: `HB-TECH-009 Payments Processing Classification`, `HB-TECH-027 Cybersecurity and Secrets Control-Plane Classification` and `HB-TECH-030 Backup, Recovery and Continuity Services Classification`.

## Required relationships

Number the sequence exactly by responsibility:

1. `HB-APP-086` emits `HB-INT-096` to `HB-APP-085` and `HB-INT-098` to `HB-APP-087`.
2. Authorised responders assess scope under `HB-CTRL-38`, preserve evidence and contain affected identities, keys, channels or workloads through `HB-APP-085` and `HB-APP-089`.
3. The payment business owner decides `stop`, `queue`, `restrict` or `reroute eligible instructions`; the figure must state that screening and duplicate controls cannot be bypassed.
4. `HB-APP-090` uses dependency context from `HB-APP-088` and sends `HB-INT-099` to `HB-APP-087` for governed recovery tasks.
5. Recovery uses protected copies, verified artefacts, identities and keys under `HB-CTRL-40`; physical clean-room design remains a stated gap.
6. Payment, settlement, account and finance owners establish a replay boundary and perform the applicable `HB-REC-012` to `HB-REC-016` comparisons.
7. `HB-APP-073` sends authorised customer or counterparty communication with delivery evidence. Label the upstream request `governed communication request interface pending`; do not invent an ID.
8. Business and technology owners validate normal service, control failback and retain incident, recovery, reconciliation and communication evidence.

## Main flow or structure

Use four participant groups: `Detection and incident`, `Business decision and payment`, `Recovery and service operation`, and `Reconciliation and communication`. Use activation bars and numbered messages. Put the three critical operations in a header note and the technology classifications in a footer note so they qualify the sequence without becoming participants.

## Alternative and exception flows

Include `alt` frames for: benign or contained detection with no recovery invocation; unsafe degraded mode rejected by the business owner; restore or identity/key validation failure; unresolved reconciliation break; and failed failback requiring continued restricted service. None may close the incident or declare normal service without evidence.

## Scope

One qualitative recovery sequence for the governed Horizon Bank payment scenario.

## Exclusions

- Threat technique, exploit path, clean-room topology, region or site, vendor products, recovery duration, RTO, RPO, impact tolerance or communication timetable.
- A claim that backup, replication, restored infrastructure or application start-up alone proves recovery.
- Invented interfaces for communication, payment restart or reconciliation.

## Accessibility requirements

Every participant group and message carries a text label; every exception frame states its condition and outcome. Use the exception accent only as a redundant cue. Minimum final sizes are 14 pt for participants and 12 pt for messages, notes and frame conditions. Accessibility text must reproduce all eight numbered responsibilities and the five exception outcomes.

## Source references

- `[BCBS-OPERATIONAL-RESILIENCE-2021]`
- `[NIST-CSF-2.0]`
- `[NIST-SP-800-34R1]`
- `examples/horizon-bank/scenario-catalogue.md`, `critical-operations.md`, `applications.md`, `interfaces.md`, `controls.md`, `reconciliations.md` and `technology-resilience.md`.

## Chapter placement and publication caption

Place after the final paragraph in Chapter 36, section `Worked recovery: payment service after cyber disruption`, and before `Batch, close and business-day operation`.

Publication caption: `Figure FIG-36-03. Cyber-disruption recovery sequence. It follows governed detection, containment, business restriction, dependency-aware recovery, replay, reconciliation, communication and failback, and it prevents technical restoration from being mistaken for recovered payment service.`

## Review criteria

- The eight numbered responsibilities match Chapter 36 and the governed scenario, interface, control and reconciliation records.
- `HB-INT-096`, `HB-INT-098` and `HB-INT-099` follow catalogue producer-to-consumer direction.
- The communication request and other unmodelled hand-offs are explicitly pending and contain no fabricated IDs.
- Unsafe degraded mode, failed validation, unresolved reconciliation and failed failback all prevent normal-service closure.
- At 4.5 inches wide, all text remains at least 12 pt, no message overlaps a lifeline, no `alt` label is clipped, and sequence numbering is continuous and unambiguous.
