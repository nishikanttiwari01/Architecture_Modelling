# FIG-50-01: Service-boundary decision model

## Purpose

Guide an architect through the evidence that may justify keeping responsibilities together, separating them logically or separating their deployment, without deriving boundaries from BIAN box counts.

## Audience

Solution architects, software and data engineers, security and resilience practitioners, application-service owners and team leads.

## Question answered

Which forces justify separating or combining application, software-service, deployment and team responsibilities?

## Notation

PlantUML decision model using `diagrams/styles/part-v-plantuml-style.puml`.

- Editable source: `diagrams/source/plantuml/FIG-50-01-service-boundary-decision-model.puml`
- Publication export: `diagrams/exported/svg/FIG-50-01-service-boundary-decision-model.svg`

## Required elements

- Starting artefacts: governed responsibility and scenario; authoritative business state; accountable owner.
- Decision lenses: business purpose and lifecycle; information authority and immediate consistency; security, privacy and control; change coupling and reuse; workload, latency and scale evidence; resilience and operational recovery; legacy and commercial constraints.
- Alternatives: `Keep together`; `Separate logical responsibilities`; `Modular boundary in one deployable application`; `Separate deployment units`; `Several logical applications on one platform`; `Retain and encapsulate`.
- Validation paths: normal, duplicate, timeout, partial failure, recovery and transition/coexistence.
- Ownership checks: `HB-ORG-121 Product Owner Role`; `HB-ORG-122 Data Owner Role`; `HB-ORG-123 Application Service Owner Role`; `HB-ORG-124 Control Owner Role`.
- Guardrail: `A BIAN Service Domain candidate, logical application, software service, deployment unit and team are different boundaries`.
- Example references: `HB-BIAN-02 Payment Responsibility Candidate` with `Pending / Unverified`; `HB-APP-033` through `HB-APP-039` as logical applications, not microservices.

## Required relationships

The decision path asks, in order: Is the business state coherent? Must an invariant hold immediately? Do authority, access or control needs differ materially? Is independent change valuable and contractable? Is independent scale or latency supported by evidence? Can the boundary fail and recover independently? Can transition preserve one authority? Each `No` or `Not evidenced` branch leads to a less distributed alternative or further analysis, never to an invented threshold.

No numeric tolerance, latency, volume, recovery objective or scoring weight may appear. `Tier 1` must not be translated into an RTO or service-level objective.

## Main flow or structure

Use a top-to-bottom question-first tree, followed by a bottom comparison strip of the six alternatives and an explicit `Record decision, consequences, measures and re-evaluation trigger` outcome. Put the BIAN guardrail beside the start, not as a decision input that chooses deployment.

## Alternative and exception flows

Show `Evidence insufficient` returning to measurement or discovery; `Shared authoritative writes` returning to keep-together or modular alternatives; `Cannot recover independently` rejecting separate deployment; and `Temporary split during transition` requiring one writer of record, reconciliation and an exit condition.

## Scope

Scope is boundary assessment.

## Exclusions

Exclude team design detail, vendor selection, concrete deployment topology, database schemas, numerical scoring and any one-to-one BIAN mapping.

## Accessibility requirements

Every branch is labelled `Yes`, `No` or `Not evidenced`. Alternatives use distinct text and border treatments, not colour alone. The main reading direction is top to bottom. Minimum text sizes are 14 pt for decisions and outcomes and 12 pt for connectors and notes.

## Source references

- `[BIAN-14-MAPPING-PV49-52]`
- `examples/horizon-bank/bian-mapping-register.md`
- `examples/horizon-bank/applications.md`
- `examples/horizon-bank/organisation-and-roles.md`
- `examples/horizon-bank/technology-resilience.md`

## Chapter placement and publication caption

Place after the numbered method in `## A practical boundary decision method`, before `## Common mapping patterns`.

`Figure FIG-50-01. Evidence-led service-boundary decision model. Business lifecycle, authority, consistency, security, change, workload, recovery and transition determine whether responsibilities stay together or separate; a BIAN candidate does not select an application, deployment unit or team.`

## Page target

Single-page portrait, maximum live area 4.5 by 7.0 inches.

## Review criteria

- All seven decision lenses, six alternatives, six validation paths and four owner roles appear.
- Every branch has a readable label and no outcome is reached through an unlabelled line.
- No numerical tolerance, target, weight or invented score appears.
- `HB-BIAN-02` is visibly `Pending / Unverified` and separate from implementation alternatives.
- The `Cannot recover independently` path cannot reach `Separate deployment units`.
- No more than four connector crossings; no clipped or overlapping decision labels.
