# FIG-52-02: Resilience and recovery control loop

## Purpose

Show recovery as a closed control loop from detection and business decision through containment, dependency-aware restoration, controlled restart, reconciliation, communication, failback and learning.

## Audience

Business-service owners, operational resilience, cyber security, operations, finance, payments and assurance stakeholders.

## Question answered

How do detection, decision, failover, repair, reconciliation and learning interact to protect a critical payment outcome?

## Notation

PlantUML control-loop activity view using `diagrams/styles/part-v-plantuml-style.puml`.

- Editable source: `diagrams/source/plantuml/FIG-52-02-resilience-recovery-control-loop.puml`
- Publication export: `diagrams/exported/svg/FIG-52-02-resilience-recovery-control-loop.svg`

## Required elements

- Scenario and outcomes: `HB-SCN-19 Recover Payment Service after Cyber Disruption`; `HB-CRIT-02 Make a Time-Critical Payment`; `HB-CRIT-18 Contain and Recover from a Material Cyber Incident`; `HB-CRIT-19 Coordinate Enterprise Service Recovery`.
- Detection and response: `HB-APP-085 Security Operations Platform`; `HB-APP-086 Enterprise Observability Platform`; `HB-CTRL-38 Security Monitoring and Incident Response`; `HB-INT-096 Security-Relevant Observability Event`; `HB-INT-098 Operational Alert to Incident`.
- Trusted dependencies: `HB-APP-011 Workforce Identity Governance`; `HB-APP-089 Secrets and Cryptographic Key Management`; `HB-SOR-08`; `HB-SOR-09`; `HB-CTRL-40 Backup, Restore and Recovery Test`.
- Orchestration and evidence: `HB-APP-090 Resilience Orchestration and Recovery`; `HB-APP-087 Information Technology Service Management`; `HB-INT-099 Recovery Workflow Handoff`.
- Restored services: `HB-APP-034`; `HB-APP-035`; `HB-APP-036`.
- Verification: `HB-REC-012 Payment Instruction to Processing Status`; `HB-REC-014 Settlement Account and Payment Ledger`.

## Required relationships

Number and connect these stages clockwise: `1 Detect`; `2 Triage and contain`; `3 Assess critical-operation impact`; `4 Decide stop, restrict or recover`; `5 Restore trusted identities, keys, data and connectivity`; `6 Activate applications in dependency order`; `7 Release traffic gradually`; `8 Reconcile unknown outcomes`; `9 Communicate and fail back`; `10 Review evidence, risks and controls`; `11 Update dependency map, runbook and exercise`. Stage 11 feeds back to detection rules, decision criteria and recovery plans.

Preserve `HB-INT-096` from `HB-APP-086` to `HB-APP-085`, `HB-INT-098` from `HB-APP-086` to `HB-APP-087`, and `HB-INT-099` from `HB-APP-090` to `HB-APP-087`.

## Main flow or structure

`HB-APP-086 Enterprise Observability Platform` emits `HB-INT-096 Security-Relevant Observability Event` to `HB-APP-085 Security Operations Platform` and `HB-INT-098 Operational Alert to Incident` to `HB-APP-087 Information Technology Service Management`. Those facts trigger `1 Detect`, `2 Triage and contain`, and `3 Assess critical-operation impact` against `HB-CRIT-02`, `HB-CRIT-18` and `HB-CRIT-19`. `4 Decide stop, restrict or recover` authorises one operating mode. On `Controlled recovery`, `HB-APP-090 Resilience Orchestration and Recovery` coordinates stage 5 restoration of `HB-APP-011`, `HB-APP-089`, `HB-SOR-08`, `HB-SOR-09` and connectivity, then stages 6 and 7 activate `HB-APP-034`, `HB-APP-035` and `HB-APP-036` in dependency order and release traffic gradually. Stage 8 runs `HB-REC-012` and `HB-REC-014`; only reconciled outcomes permit stage 9 communication and failback. Stages 10 and 11 review evidence and update detection rules, decision criteria, dependency maps, runbooks and exercises, closing the loop at `1 Detect`.

## Alternative and exception flows

At stage 4 show explicit branches `Stop safely`, `Restricted service`, and `Controlled recovery`. At stages 5 to 8 show `Integrity not proven`, `Dependency unavailable`, `Capacity or external network constrained`, and `Unknown payment outcome`; each loops to containment, restriction or investigation rather than automatic replay. Reconciliation failure prevents normal-service declaration and failback.

## Scope

Scope is the recovery control loop for payment service.

## Exclusions

Exclude threat exploitation detail, physical clean-room design, named regions or products, numerical impact tolerance, Service-Level Objective, Recovery Time Objective or Recovery Point Objective, and claims that technical restart alone restores the critical operation.

## Accessibility requirements

Every stage is numbered and named. Loop direction uses arrowheads and a textual reading-order note. Exception branches use explicit words and a heavy border, not red alone. Minimum text sizes are 14 pt and 12 pt.

## Source references

- `[BCBS-RESILIENCE-PV52]`
- `[NIST-ZERO-TRUST-PV52]`
- `examples/horizon-bank/scenario-catalogue.md`
- `examples/horizon-bank/critical-operations.md`
- `examples/horizon-bank/interfaces.md`
- `examples/horizon-bank/reconciliations.md`

## Chapter placement and publication caption

Place after the numbered trace in `## Worked recovery trace: payment service after cyber disruption`, before `## Selecting the right operational model`.

`Figure FIG-52-02. Resilience and recovery control loop for payment service. Detection and containment lead to an explicit business decision, dependency-aware restoration, controlled traffic, reconciliation and learning; service is not declared restored while integrity or payment outcomes remain unknown.`

## Page target

Single-page portrait, maximum live area 4.5 by 7.0 inches.

## Review criteria

- All eleven numbered stages appear in clockwise order and stage 11 returns to stages 1, 4 and 5.
- The three interface directions are exact.
- The stop, restrict and recover branches are all visible.
- Reconciliation failure blocks normal-service declaration and failback.
- No numeric objective, physical product or automatic-replay assumption appears.
- No more than three connector crossings and no clipped, overlapping or sub-12-pt text.
