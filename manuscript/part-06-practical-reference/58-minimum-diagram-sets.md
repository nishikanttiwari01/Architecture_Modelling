---
title: "Minimum Diagram Sets"
chapter: 58
part: "part-06-practical-reference"
status: "Ready for Author Approval"
author: "Nishikant Tiwari"
last_updated: "2026-08-06"
---

# 58. Minimum Diagram Sets

## Chapter purpose

Give a decisive default answer to "which diagrams do we need?" for eight recurring project contexts. Chapter 57, *How to Choose the Right Diagram*, gives a method for one question. This chapter gives a list you can copy into a project plan, plus what to refuse to draw.

A minimum set is not a minimum-effort set. It is the smallest collection that still lets the people funding, building, operating and reviewing the work decide with evidence. Anything beyond it must name a decision it supports.

## Reader outcomes

By the end of this chapter, you should be able to:

- name a defensible starting set for each of eight contexts, with notation and abstraction level;
- justify each artefact by the decision it supports, not by convention;
- state what you left out and why the omission is safe; and
- decide what to add first when the context hardens.

## Prerequisites and dependencies

Chapter 57 establishes the question-first method compressed here into defaults. Part II supplies the notations used: the Unified Modeling Language (UML), Business Process Model and Notation (BPMN), Decision Model and Notation (DMN), ArchiMate and the C4 model. Chapter 23, *Modelling Decisions and Business Rules*, covers decision tables and Architecture Decision Records (ADRs), and Chapter 30, *Change and Migration*, supplies the transition and cutover discipline.

The vocabulary of view, viewpoint, model kind and correspondence comes from ISO/IEC/IEEE 42010. A minimum set is an opinionated selection, not a claim about what that standard requires.

## Required models and artefacts

Every set here is assembled from six artefact kinds, which matter more than the lists because a new context is usually a new mixture of the same six.

| Artefact kind | Question it answers | Default notation | Typical size |
|---|---|---|---|
| Scope view | What is in, what is out, who uses it | C4 System Context or value-stream page | One page |
| Structure view | What the parts are, what each owns | C4 Container, landscape, context map | One page per system |
| Behaviour view | What happens in what order, including failure | UML sequence, C4 dynamic, BPMN | Two pages |
| Information view | What the nouns mean, which store is authoritative | Conceptual class model, system-of-record table | 10 to 25 entities |
| Contract artefact | What a consumer may rely on | OpenAPI, AsyncAPI, DMN table, register | One per interface or rule set |
| Decision and quality record | Why it is like this, how well it must behave | ADR plus quality scenarios | Five to ten records |

The arc42 template makes the same point: prefer relevance over completeness, and leave out parts of a system that are normal, simple or standardised. Quality attribute scenarios use the Software Engineering Institute six-part structure of source, stimulus, artefact, environment, response and response measure. A set with none is incomplete, not minimal.

## Worked examples

The Simple Online Store carries the small-application set, using its stable names. Horizon Bank carries the regulated-change set, using catalogued identifiers from `examples/horizon-bank/`.

## Source requirements

Notation facts come from the primary sources listed at the end of the chapter, including the Object Management Group, The Open Group, the official C4 documentation, the National Institute of Standards and Technology (NIST) and the Basel Committee on Banking Supervision.

The composition of each set is the author's recommendation. No standard mandates these lists, and a banking artefact named here is a Horizon Bank teaching design, not a regulatory requirement.

## Small application

One team, one deployable system, one production environment.

**Decisions the set must support.** Who uses this and what is outside our control; what runs and what stores data; what the nouns mean; and whether the riskiest flow survives a misbehaving third party.

**The minimum set.**

1. A C4 System Context diagram (level 1): Customer, Customer Support Agent, Online Store, Payment Provider System, Delivery Partner System. One page, no internal detail.
2. A C4 Container diagram of the Online Store (level 2): Web Application, API Application, Order Database, Notification Worker. The official C4 documentation defines a container as an application or a data store, so it is not automatically a Docker container or a Kubernetes Pod.
3. One conceptual UML class diagram: Customer, Product, Basket, Order, Payment, Shipment. Names, relationships and multiplicities only.
4. One UML sequence diagram for place order and take payment, showing what happens when the Payment Provider System times out.
5. Three to six ADRs in the lightweight Nygard format, plus three quality attribute scenarios.

**Deliberately excluded.** C4 component diagrams, because the container view plus the code answers that question with less drift. Code-level diagrams, which the official C4 documentation calls optional and not recommended except for the most important or complex components. Deployment diagrams, because one environment makes the pipeline definition the honest description.

**First addition when it gets harder.** A C4 deployment diagram once a second environment appears, then a UML state machine for `Order` once its statuses pass about six.

## Microservices solution

Several independently deployable services owned by more than one team, mixing synchronous and asynchronous exchange.

**Decisions the set must support.** Where the boundaries are; which service owns which data; whether an exchange is synchronous or event-driven; and what a caller does when a dependency fails.

**The minimum set.**

1. A bounded-context map in domain-driven design vocabulary, with relationships labelled using published patterns such as customer and supplier, conformist or anti-corruption layer.
2. A C4 Container diagram (level 2) in which each deployable service and each data store is one container. One container may run as many replicas; the view shows responsibility, not instance count.
3. An OpenAPI 3.1.1 description for every synchronous interface another team consumes.
4. An AsyncAPI 3.1.0 document covering servers, channels, operations and messages, with envelopes carrying the CloudEvents 1.0.2 required attributes `id`, `source`, `specversion` and `type`.
5. Two behaviour views of the most important transaction: the normal path, and the failure and compensation path.

**Deliberately excluded.** A chart showing every service at once, unreadable at the moment it becomes accurate. Class diagrams inside each service. Per-service deployment diagrams, because platform manifests are generated. A canonical enterprise data model, which restores the coupling the boundaries were meant to remove.

**First addition when it gets harder.** A topology view once the runtime spans regions or clusters, then a failure-mode table giving, per dependency, the timeout, retry policy, idempotency key and fallback.

## Enterprise transformation

A multi-year, multi-programme change funded at portfolio level.

**Decisions the set must support.** Which capability change is funded; which parts of the landscape are affected; what the intermediate states are; and who may approve a deviation.

**The minimum set.**

1. A capability map, two levels deep, with one scored overlay. The TOGAF Series Guides on business capabilities and value streams supply the concepts.
2. A value-stream to capability cross-map, kept as one table rather than a diagram.
3. Baseline and target application landscapes at logical-application level, drawn from one element list so the difference is visible rather than argued.
4. One plateau view per intermediate state, using ArchiMate 4 `Plateau` and `Work Package`. ArchiMate 4 removed the `Gap` element, so express difference through plateaus, outcomes and prose.
5. A decision log holding the five to ten choices that constrain everything downstream.

The TOGAF Standard, 10th Edition separates its Fundamental Content, including the Architecture Development Method, from its Series Guides: transformation needs a method and a small content set, not a complete model.

**Deliberately excluded.** A full ArchiMate model of the enterprise. Process models below Level 2. Technology-node detail. Any current-state interface inventory that no funded decision depends on.

**First addition when it gets harder.** A dependency and sequencing view once more than about three programmes contend for the same applications. Chapter 30 supplies the wave discipline it needs.

## Business-process transformation

Redesign of how work flows through people and teams, where the software may barely change.

**Decisions the set must support.** Which process is in scope; who does what; where the handovers, waits and rework loops are; which rules can be automated; and what the exception path is.

**The minimum set.**

1. A one-page scope view: the value stream, or the Level 1 and Level 2 decomposition, with the change boundary marked.
2. A BPMN 2.0.2 collaboration diagram of the current process, pools for participants and lanes for roles, at one consistent granularity.
3. A BPMN 2.0.2 collaboration diagram of the target process using the same pools and lanes, so the two can be laid side by side.
4. DMN 1.5 decision tables for the rules lifted out of the gateways, each with an explicit hit policy and a named owner.
5. A measurement table: per step, volume, elapsed time, touch time, rework rate and owner.

**Deliberately excluded.** BPMN choreography and conversation diagrams, which answer questions this context rarely asks. Sub-process explosion below the level at which a decision changes. Application architecture inside the process diagram. Simulation, until the measurement table holds real numbers.

**First addition when it gets harder.** A DMN Decision Requirements Diagram once the same decision serves more than one process, then a state model when the process is really a long-lived case with reopenings.

## Data platform

A platform that ingests, transforms and serves data to analysts, applications and reports.

**Decisions the set must support.** What each figure means; which store is authoritative; how data moves to consumption; who may see it; and whether a published number can be defended.

**The minimum set.**

1. A conceptual data model of 10 to 25 entities by subject area, with no keys, data types or physical names.
2. A source-to-consumption lineage view at dataset granularity. W3C PROV-DM supplies a stable vocabulary: entities, the activities that generated them and the agents responsible.
3. A system-of-record and ownership table: data domain, authoritative source, owner, permitted distribution.
4. A logical model of the served layer only, with the grain of every fact stated in one sentence.
5. A data quality and control table: rule, dimension, threshold, owner and action on breach. DAMA-DMBOK provides the practitioner framing for these dimensions.

**Deliberately excluded.** Physical models of raw and staging layers, which are generated and change weekly. Entity relationship models of every source system. A canonical enterprise data model. Pipeline graphs from the orchestrator, which show scheduling rather than architecture.

**First addition when it gets harder.** A classification and retention overlay once personal or regulated data arrives, then column-level lineage for the figures that must be defended.

## Integration programme

A programme whose product is the connections between systems, not a system of its own.

**Decisions the set must support.** Which systems exchange what; whether each exchange is synchronous, event-driven or file-based; who owns each contract; and how duplicates and retries are handled.

**The minimum set.**

1. An interface register kept as a table rather than a picture. Horizon Bank's `examples/horizon-bank/interfaces.md` shows the workable columns: identifier, name, type, direction, producer, consumer, information carried, security classification and owner. `HB-INT-002 Mobile Customer Authentication` is typed as an API produced by `HB-APP-008` and consumed by `HB-APP-002`, which settles ownership without a diagram.
2. One integration landscape diagram per business domain, not per programme, at logical-application level.
3. Machine-readable contracts: OpenAPI 3.1.1 for request and response interfaces, AsyncAPI 3.1.0 for message-driven ones, CloudEvents 1.0.2 for the envelope.
4. Two sequence diagrams for the highest-volume exchange: the normal path, and the retry, duplicate and dead-letter path.

**Deliberately excluded.** A canonical message model as a precondition. Middleware internals. A diagram per interface, the fastest way to build a set nobody maintains. Protocol detail on the landscape view.

**First addition when it gets harder.** An idempotency and ordering column once delivery is at-least-once, then a jurisdiction or legal-entity column once interfaces cross those boundaries.

## Cloud migration

Moving existing workloads to a cloud platform, in whole or in part.

**Decisions the set must support.** Which workloads move and in which form; what the target runtime is; what depends on what; how each workload recovers; and what stays put.

**The minimum set.**

1. A workload inventory with a disposition per application (retain, rehost, replatform, refactor, replace or retire), plus target service and deployment models. NIST SP 800-145 supplies the definitions: Infrastructure, Platform and Software as a Service, and the private, community, public and hybrid deployment models.
2. Current and target C4 deployment diagrams with nested deployment nodes, each scoped to one named environment.
3. A dependency map at application and data level, scoped to the wave being moved, not the whole estate.
4. A trust boundary view showing network ingress and egress, where identities are issued and credentials held.
5. A resilience table: per workload, failure modes, recovery approach and acceptable data loss. The AWS Well-Architected Reliability Pillar is useful informative practice for populating it.

**Deliberately excluded.** A target diagram of every account, subscription and landing zone. Kubernetes object-level diagrams, because the manifests described in the Kubernetes documentation are authoritative and redrawing them adds drift. Vendor reference architectures and cost models presented as architecture.

**First addition when it gets harder.** A data residency overlay when jurisdictions differ, then a per-wave cutover and fallback view following Chapter 30.

## Regulated banking change

A change touching a critical operation, a control or a reported figure.

**Decisions the set must support.** Which critical operation is affected; which controls must keep operating; where authoritative data lives; what evidence a supervisor can be shown; and whether the change is reversible once money has moved.

**The minimum set.**

1. A scope statement anchored to catalogued identifiers rather than prose, so impact analysis is mechanical.
2. An end-to-end flow for the affected scenario at logical-application level, with interface identifiers on the arrows.
3. A control placement view showing which control operates at which step and what evidence it leaves.
4. Field-level lineage for figures that reach a reported output. The Basel Committee expects data architecture to sustain risk data aggregation and reporting in normal times and under stress, which is a lineage question before a tooling question.
5. A dependency and resilience map for the critical operation covering people, applications, interfaces, external networks and third parties, following the Basel Committee's resilience principles.
6. A transition and fallback view with a named cutover authority, plus the decision record authorising it.

| Artefact | Horizon Bank anchors for an immediate domestic payment change |
|---|---|
| Scope statement | `HB-PROC-120`, `HB-CRIT-02` Make a Time-Critical Payment, `HB-DATA-08` |
| End-to-end flow | `HB-SCN-09` across `HB-APP-002`, `HB-APP-033`, `HB-APP-034`, `HB-APP-035` |
| Control placement | `HB-CTRL-14` funds validation, `HB-CTRL-15` duplicate and idempotency, `HB-CTRL-16` clearing and nostro breaks |
| Lineage | `HB-APP-058` to `HB-APP-059` to `HB-APP-062` |
| Resilience map | `HB-CRIT-02` dependencies including `HB-APP-035`, its external network and `HB-APP-090` |
| Transition and fallback | Current, transition and target for `HB-APP-034`, reconciled via `HB-APP-060` |

**Deliberately excluded.** A full BIAN mapping. The BIAN Service Landscape 14.0 is a reference classification of Service Domains, useful for checking coverage and comparing vocabulary with vendors; a Service Domain is not a deployable microservice and should not be treated as a delivery unit. Also excluded: bank-wide landscape refreshes, vendor package internals and new capability maps.

**First addition when it gets harder.** A legal-entity and jurisdiction overlay once the change crosses entities, then a financial-crime view adding `HB-CTRL-02` and `HB-APP-018` once payments cross borders.

## Worked example

Horizon Bank proposes to offer immediate domestic payments inside `HB-APP-002` Retail Mobile Banking. The team's first artefact list ran to seventeen items, including a refreshed capability map, a BIAN mapping for the payments domain, class diagrams for the new screens and a Kubernetes topology diagram.

The architect applied the regulated-change set. Scope was fixed to `HB-PROC-120`, `HB-CRIT-02` and `HB-DATA-08`. The flow for `HB-SCN-09` was drawn once at logical-application level, with `HB-INT-015` and the routing interfaces labelled on the arrows. Placing `HB-CTRL-14`, `HB-CTRL-15` and `HB-CTRL-16` against that flow exposed that duplicate control had been designed only for the existing web channel. The resilience map surfaced an external network dependency the mobile team had missed. A transition view kept the existing channel live for one release, reconciled through `HB-APP-060`.

Six artefacts replaced seventeen. The capability map went because no capability boundary changed, and the BIAN mapping because no Service Domain was created or retired and `bian-mapping-register.md` already carries the vocabulary comparison. Class diagrams went because the code answers that question, and the topology diagram because manifests are authoritative.

The same method on the Simple Online Store yields four artefacts, because it has no critical operation, control catalogue or reported figure. The method is constant; the context decides how much applies.

## Quick-reference summary

![A shared core of three artefact kinds, the addition each of eight contexts makes to it, and what every context excludes](../../diagrams/exported/svg/FIG-58-01-shared-core-and-context-additions.svg)

Figure FIG-58-01. The shared core, and what each context adds to it. It shows the argument of this chapter in one view: the eight contexts differ far less than they appear to, because each one starts from the same small core.

Read the core, then the single card matching your context. The rules band and the exclusion band apply everywhere, and the exclusions are decisions rather than oversights.

| Context | Primary decisions | Minimum set | First addition | Common over-modelling trap |
|---|---|---|---|---|
| Small application | Scope, structure, nouns, riskiest flow | C4 context; C4 container; class model; one sequence diagram; ADRs | Deployment diagram, then an `Order` state machine | A component diagram per container |
| Microservices solution | Boundaries, data ownership, sync versus async | Context map; C4 container; OpenAPI; AsyncAPI with CloudEvents; two behaviour views | Topology view, then a failure-mode table | One chart showing every service |
| Enterprise transformation | Funded capability change, landscape impact, intermediate states | Capability map; value-stream cross-map; baseline and target landscapes; plateau views; decision log | Cross-programme wave view | Modelling the current state before the target is agreed |
| Business-process transformation | Scope, roles, handovers, rules, exceptions | Scope page; current and target BPMN collaborations; DMN tables; measurement table | Decision Requirements Diagram, then a case state model | Thresholds duplicated in gateways and tables |
| Data platform | Meaning, authority, movement, access, defensibility | Conceptual model; dataset lineage; system-of-record table; served-layer model; quality table | Classification overlay, then column lineage | Modelling every source system in full |
| Integration programme | Exchanges, styles, contract ownership, failure handling | Interface register; one landscape per domain; OpenAPI and AsyncAPI contracts; two sequence diagrams | Idempotency and ordering columns | A diagram per interface, not a register |
| Cloud migration | Disposition, target runtime, dependencies, recovery | Workload inventory; current and target deployment views; dependency map; trust boundary view; resilience table | Residency overlay, then a cutover view | Recolouring the old infrastructure diagram |
| Regulated banking change | Critical operation, controls, data authority, evidence | Anchored scope; end-to-end flow; control placement; field lineage; resilience map; transition view | Legal-entity overlay, then a financial-crime view | A target diagram with no control or evidence |

A practical budget: four to six artefacts in a delivery context and five to seven in a regulated one. Treat the eighth as a request that must name its decision.

## Key takeaways

- The set is decided by the decisions in front of you, not the notation you know best. Two systems of identical size in different regulatory contexts need different sets.
- Exclusions are part of the deliverable. Recording "no component diagrams, because the container view plus the code answers that question" prevents the same argument every sprint.
- Contracts are models: an OpenAPI or AsyncAPI document earns its place more reliably than a third box-and-line diagram.
- Every set needs one deliberately abnormal view, because teams draw the happy path by instinct and the failure path only when forced.
- In regulated change, control placement and lineage are what reviewers ask for, and almost always what is missing.
- A register beats a gallery: one maintained interface table outperforms fifty diagrams accurate only on the day they were drawn. When a set stops being maintained, remove artefacts rather than scheduling a refresh, because a stale diagram costs more than none.

## Practical exercise

A mid-sized insurer is replacing its claims intake. Claims arrive by web form, telephone and broker file. Intake spans four applications, uses a rules spreadsheet maintained by two people, feeds a regulatory return, and must keep operating throughout. The programme runs eighteen months.

Decide which contexts apply, then produce one artefact list of no more than seven items. For each, state the notation, abstraction level, decision supported and reviewer. Then list three artefacts you were tempted to include and why each is excluded. Finally, name the artefact you would add first if the change crossed two legal entities.

Review criteria. A strong answer treats this as a business-process transformation with a regulated overlay, not a microservices programme. It includes current and target BPMN collaborations with matching pools, DMN tables replacing the spreadsheet with a hit policy and owner, an interface register covering the broker file route, lineage for the return, and a transition view that keeps intake running. It excludes a capability map (no boundary changes), per-team service diagrams (no boundary decision is open) and a full current-state landscape (four applications, already registered). The first addition is a legal-entity and jurisdiction overlay on the register and lineage, because entitlement, retention and reporting obligations may differ. A weak answer lists artefacts by notation, names no reviewer and omits the failure path.

## Review checklist

- [ ] Every artefact names the decision it supports and the person who reviews it.
- [ ] The set contains a scope view, a structure view and at least one behaviour view.
- [ ] One behaviour view shows a failure, exception or compensation path.
- [ ] Abstraction levels are stated and not mixed within a view.
- [ ] Contracts are machine-readable where a consumer depends on them.
- [ ] Exclusions are written down with their reasons, and the set has an owner and a review trigger.
- [ ] Quality attribute scenarios exist for the most demanding requirements, and in regulated contexts control placement and lineage exist before the target view is approved.
- [ ] No artefact duplicates content already held authoritatively in code, manifests or a register, and the total count is justified against the budget.

## References and further reading

- [C4-OFFICIAL] C4 model, *The C4 model for visualising software architecture*, c4model.com, accessed 2026-08-06. Normative for the C4 levels, the container definition and the guidance that code diagrams are optional and not recommended except for the most important or complex components.
- [OMG-UML] Object Management Group, *Unified Modeling Language*, version 2.5.1, December 2017. Normative for the class, sequence and state machine diagrams used.
- [OMG-BPMN] Object Management Group, *Business Process Model and Notation*, version 2.0.2, January 2014. Normative for collaboration diagrams, pools and lanes.
- [OMG-DMN-1.5] Object Management Group, *Decision Model and Notation*, version 1.5, adopted August 2024. Normative for decision tables, hit policies and Decision Requirements Diagrams.
- [OPEN-GROUP-ARCHIMATE-4] The Open Group, *ArchiMate 4 Specification*, version 4, 27 April 2026. Normative for `Plateau`, `Work Package` and the removal of `Gap`.
- [OPEN-GROUP-TOGAF-10] The Open Group, *The TOGAF Standard, 10th Edition*, C220, launched 25 April 2022, page accessed 2026-08-06. Normative only for the separation of Fundamental Content from the Series Guides; the specification text is licence-restricted.
- [OPEN-GROUP-BIZARCH-GUIDES-2022] The Open Group Architecture Forum, *TOGAF Series Guide: Business Capabilities V2* (G211) and *Value Streams* (G178), 25 April 2022. Normative for capability and value-stream concepts.
- [ISO-42010] ISO/IEC/IEEE 42010:2022, *Software, systems and enterprise, Architecture description*, 2022. Normative for view, viewpoint, model kind and correspondence.
- [SEI-QAS-2013] Software Engineering Institute, Carnegie Mellon University, *Eliciting and Specifying Quality Attribute Requirements*, 2013. Informative for the six-part quality attribute scenario.
- [ARC42-TEMPLATE-9.0] arc42, *arc42 architecture documentation template*, version 9.0, July 2025, CC BY-SA 4.0, accessed 2026-08-06. Informative and freely reusable; supports relevance over completeness.
- [NYGARD-ADR-2011] Michael Nygard, *Documenting Architecture Decisions*, 15 November 2011. Informative for the lightweight ADR format.
- [DDD-REFERENCE-2015] Eric Evans, *Domain-Driven Design Reference: Definitions and Pattern Summaries*, March 2015. Informative for the bounded-context map and its patterns.
- [OPENAPI-3.1.1] OpenAPI Initiative, *OpenAPI Specification*, version 3.1.1, 24 October 2024. Normative for synchronous interface contracts.
- [ASYNCAPI-3.1.0] AsyncAPI Initiative, *AsyncAPI Specification*, version 3.1.0, 31 January 2026. Normative for servers, channels, operations and messages.
- [CNCF-CLOUDEVENTS-1.0.2] CloudEvents project, Cloud Native Computing Foundation, *CloudEvents Specification*, version 1.0.2. Normative for the required attributes `id`, `source`, `specversion` and `type`.
- [NIST-SP-800-145] National Institute of Standards and Technology, *The NIST Definition of Cloud Computing*, SP 800-145, September 2011. Normative for the service and deployment models.
- [KUBERNETES-DOCS-2026] Kubernetes project, *Kubernetes documentation*, accessed 2026-08-06. Informative; manifests are authoritative over redrawn diagrams.
- [AWS-WA-RELIABILITY-2026] Amazon Web Services, *AWS Well-Architected Framework, Reliability Pillar*, accessed 2026-08-06. Informative vendor guidance for the resilience table.
- [DAMA-DMBOK2-2017] DAMA International, *DAMA-DMBOK, Data Management Body of Knowledge*, second edition, 2017. Informative for data quality dimensions and ownership.
- [W3C-PROV-DM-2013] W3C, *PROV-DM: The PROV Data Model*, W3C Recommendation, 30 April 2013. Normative for the lineage vocabulary of entity, activity and agent.
- [BCBS-239] Basel Committee on Banking Supervision, *Principles for effective risk data aggregation and risk reporting*, 9 January 2013. Official principles behind the lineage artefact; illustrative for a fictional bank.
- [BCBS-OPERATIONAL-RESILIENCE-2021] Basel Committee on Banking Supervision, *Principles for operational resilience*, BCBS d516, 31 March 2021. Official principles behind the resilience map; not a jurisdictional requirement.
- [BIAN-SERVICE-LANDSCAPE-14] BIAN, *BIAN Service Landscape*, version 14.0, February 2026. Official guidance; a reference classification, not a delivery unit.
