# FIG-52-01: Deployment, security and observability view

## Purpose

Connect selected payment logical responsibilities to technology-neutral runtime placement, explicit trust and identity controls, telemetry processing and operational ownership.

## Audience

Platform, security, resilience, operations, application-service, data and solution architecture stakeholders.

## Question answered

How do logical responsibilities map to runtime, trust, telemetry and operational ownership without inventing a physical product or topology?

## Notation

PlantUML deployment view using `diagrams/styles/part-v-plantuml-style.puml`. Runtime nodes are logical execution zones, not selected regions, clusters or machines.

- Editable source: `diagrams/source/plantuml/FIG-52-01-deployment-security-observability-view.puml`
- Publication export: `diagrams/exported/svg/FIG-52-01-deployment-security-observability-view.svg`

## Required elements

- External zone: `Customer or operations channel`; `Payment external networks`.
- Access and integration zone: `HB-APP-075 API Management Platform`; `HB-APP-077 Enterprise Messaging Platform`; `HB-APP-078 Managed File Transfer Platform`, each labelled with its current or target state from the catalogue.
- Payment runtime zone: logical deployments for `HB-APP-034 Payment Orchestration`, `HB-APP-035 Payment Routing and Clearing`, and `HB-APP-036 Settlement and Nostro Management`. Each must be labelled `Logical application mapped to one or more deployment units, physical mapping pending`.
- Data zone: `HB-SOR-08 Payment Instruction and Processing Authority`; `HB-SOR-09 Settlement and Correspondent Position Authority`; `Backup and recovery copy, not authoritative while inactive`.
- Identity and key control plane: `HB-APP-011 Workforce Identity Governance`; `HB-APP-089 Secrets and Cryptographic Key Management`; `Service identity and policy enforcement point`.
- Observability and operations: `Instrumented runtime`; `Telemetry collection and redaction`; `HB-APP-086 Enterprise Observability Platform`; `HB-APP-085 Security Operations Platform`; `HB-APP-087 Information Technology Service Management`; `HB-APP-088 Configuration and Service Inventory`; `HB-ORG-123 Application Service Owner Role`.
- Technology and outcome: `HB-TECH-009 Payments Processing Classification`; `HB-TECH-027 Cybersecurity and Secrets Control-Plane Classification`; `HB-TECH-028 Observability and Service Operations Classification`; `HB-CRIT-02 Make a Time-Critical Payment`.

## Required relationships

- Logical application-to-deployment links use `may be realised by`, never one-to-one placement.
- Service and workforce identities **authenticate and obtain explicit access decisions** before crossing runtime and data boundaries.
- `HB-APP-089` **provides governed secrets and keys** and **publishes** `HB-INT-097 Cryptographic Audit Event` to `HB-APP-085`.
- Payment runtimes emit traces, metrics and logs to `Telemetry collection and redaction`, which sends governed telemetry to `HB-APP-086`.
- `HB-APP-086` **sends** `HB-INT-096 Security-Relevant Observability Event` to `HB-APP-085` and **sends** `HB-INT-098 Operational Alert to Incident` to `HB-APP-087`.
- `HB-APP-088` **provides** `HB-INT-054 Service and Ownership Inventory` to `HB-APP-087`.
- `HB-APP-087` routes incidents and evidence to `HB-ORG-123`; the service owner does not replace product, data or control owners.
- `HB-SOR-08` and `HB-SOR-09` remain separate authorities; replication or backup must not be labelled authority transfer.

## Main flow or structure

Use nested deployment zones from external boundary to access/integration, payment runtime, data, control plane and operations. Draw named trust boundaries for internet or external network, service identity, data custody, administrative control and telemetry. Put `Physical environment, product, region, node and quantity: governed gap` in a visible limitation note.

## Alternative and exception flows

Show denied policy decision, unavailable key service, telemetry redaction failure, actionable operational alert, security escalation and recovery-copy restore requiring validation and reconciliation before authority resumes. No exception path bypasses identity, keys or data integrity.

## Scope

Scope is a technology-neutral logical deployment and operations teaching view.

## Exclusions

Exclude Kubernetes object selection, cloud provider, region, availability zone, node count, database product, protocol endpoint, capacity number, Service-Level Objective, impact tolerance, Recovery Time Objective and Recovery Point Objective.

## Accessibility requirements

Every trust boundary states its basis in text. Runtime, control, information, external and exception roles use both labels and border patterns. Telemetry types are written on arrows. Element text is at least 14 pt and relationship text at least 12 pt.

## Source references

- `[NIST-ZERO-TRUST-PV52]`
- `[OPENTELEMETRY-PV52-2026]`
- `[KUBERNETES-DEPLOYMENT-PV52-2026]`
- `[BCBS-RESILIENCE-PV52]`
- `examples/horizon-bank/applications.md`
- `examples/horizon-bank/interfaces.md`
- `examples/horizon-bank/technology-resilience.md`

## Chapter placement and publication caption

Place after `## Operational ownership and runbooks`, before `## Worked recovery trace: payment service after cyber disruption`.

`Figure FIG-52-01. Technology-neutral deployment, security and observability view for selected payment responsibilities. Logical applications may map to several deployment units, access is explicit, telemetry is redacted and routed to action, and physical products and recovery objectives remain governed gaps.`

## Page target

Two-page landscape spread, maximum live area 10.0 by 7.0 inches, with no critical content in the central 0.5-inch gutter band.

## Review criteria

- All required applications, authorities, classifications and critical operation appear with exact IDs and names.
- Five named trust boundaries or trust changes are visible.
- `HB-INT-054`, `HB-INT-096`, `HB-INT-097` and `HB-INT-098` match catalogue direction.
- No logical application is shown as exactly one Pod, node, database or deployment unit.
- Telemetry collection and redaction occurs before `HB-APP-086`; secrets never enter telemetry.
- No numerical target or physical product is invented.
- No more than eight connector crossings; none crosses the gutter or obscures a boundary label.
