# Removed apparatus

Every `##` section removed from the manuscript by Pass A, kept verbatim so nothing is
lost. Anything under **Flagged** was *not* removed: it carries reader-facing content
and needs a decision about where that content belongs.


## manuscript/appendices/appendix-a-diagram-selector.md

### Completion checklist

- [ ] Fits its intended quick-reference format.
- [ ] Uses terminology consistent with the main manuscript.
- [ ] Cross-references the relevant chapters.
- [ ] Has been reviewed for accuracy and readability.

## manuscript/appendices/appendix-b-uml-quick-reference.md

### Completion checklist

- [ ] Fits its intended quick-reference format.
- [ ] Uses terminology consistent with the main manuscript.
- [ ] Cross-references the relevant chapters.
- [ ] Has been reviewed for accuracy and readability.

## manuscript/appendices/appendix-c-bpmn-quick-reference.md

### Completion checklist

- [ ] Fits its intended quick-reference format.
- [ ] Uses terminology consistent with the main manuscript.
- [ ] Cross-references the relevant chapters.
- [ ] Has been reviewed for accuracy and readability.

## manuscript/appendices/appendix-d-archimate-quick-reference.md

### Completion checklist

- [ ] Fits its intended quick-reference format.
- [ ] Uses terminology consistent with the main manuscript.
- [ ] Cross-references the relevant chapters.
- [ ] Has been reviewed for accuracy and readability.

## manuscript/appendices/appendix-e-c4-quick-reference.md

### Completion checklist

- [ ] Fits its intended quick-reference format.
- [ ] Uses terminology consistent with the main manuscript.
- [ ] Cross-references the relevant chapters.
- [ ] Has been reviewed for accuracy and readability.

## manuscript/appendices/appendix-f-data-modelling-quick-reference.md

### Completion checklist

- [ ] Fits its intended quick-reference format.
- [ ] Uses terminology consistent with the main manuscript.
- [ ] Cross-references the relevant chapters.
- [ ] Has been reviewed for accuracy and readability.

## manuscript/appendices/appendix-g-bian-quick-reference.md

### Completion checklist

- [ ] Fits its intended quick-reference format.
- [ ] Uses terminology consistent with the main manuscript.
- [ ] Cross-references the relevant chapters.
- [ ] Has been reviewed for accuracy and readability.

## manuscript/appendices/appendix-h-glossary-sources.md

### Completion checklist

- [ ] Fits its intended quick-reference format.
- [ ] Uses terminology consistent with the main manuscript.
- [ ] Cross-references the relevant chapters.
- [ ] Has been reviewed for accuracy and readability.

## manuscript/part-01-fundamentals/01-what-is-architecture-modelling.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- Explain why architecture modelling is useful.
- Distinguish architecture, model, diagram, view, viewpoint, notation, method and framework.
- Explain why every model is a deliberate simplification.
- Identify the audience and question for a model before choosing a diagram.
- Recognise common mistakes when people use diagrams as if they were complete architecture.
- Apply the idea to a simple online store and to Horizon Bank.

### Required models and artefacts

- Conceptual model, view and reality diagram
- Stakeholder-to-view table

### Worked examples

- Simple Online Store
- Horizon Bank

### Source requirements

- `[ISO-42010]` supports vocabulary for architecture descriptions, stakeholders, concerns, views and viewpoints.
- Chapter examples are original and use the repository's Simple Online Store and Horizon Bank case studies.

## manuscript/part-01-fundamentals/02-model-view-viewpoint.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- Explain the difference between a model, a view and a viewpoint.
- Connect stakeholders and concerns to the views they need.
- Use a viewpoint specification to guide modelling work.
- Maintain consistency between related views.
- Create a small viewpoint map and cross-view traceability matrix.
- Apply the ideas to the Simple Online Store and Horizon Bank examples.

### Required models and artefacts

- Viewpoint map
- Cross-view traceability matrix
- FIG-02-01: From Stakeholder Concerns to Architecture Views

### Worked examples

- Online store viewpoints
- Banking transformation viewpoints

### Source requirements

- `[ISO-42010]` supports vocabulary for architecture descriptions, stakeholders, concerns, architecture views, architecture viewpoints, architecture models, model kinds and correspondences.
- Chapter examples are original and use the repository's Simple Online Store and Horizon Bank case studies.

## manuscript/part-01-fundamentals/03-reading-architecture-diagrams.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- Read a diagram by starting with its title, purpose, audience and viewpoint.
- Identify scope, boundary, actors, systems, responsibilities and relationship direction.
- Use notation, legends and labels without guessing.
- Separate logical, physical, ownership and trust-boundary information.
- Spot omissions, assumptions and common quality problems.
- Apply a diagram-reading checklist to the Simple Online Store and Horizon Bank.

### Required models and artefacts

- FIG-03-01: Annotated online store context diagram
- FIG-03-02: Flawed Horizon Bank Payment Diagram
- FIG-03-03: Reviewed Horizon Bank Payment Diagram
- Diagram-reading checklist

### Worked examples

- Online store diagram
- Bank payment diagram

### Source requirements

- `[ISO-42010]` supports the vocabulary of views, viewpoints, stakeholders and concerns.
- `[C4-OFFICIAL]` supports the C4 model (Context, Containers, Components and Code) System Context style used in the Simple Online Store example.
- Chapter examples are original and use the repository's Simple Online Store and Horizon Bank case studies.

## manuscript/part-02-modelling-languages/04-uml.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- Explain what Unified Modeling Language (UML) is and where it helps architecture work.
- Distinguish structure diagrams, behaviour diagrams and interaction diagrams.
- Choose between use case, class, component, sequence, activity, state machine and deployment diagrams.
- Read common UML notation without guessing what boxes and arrows mean.
- Apply UML selectively to the Simple Online Store and Horizon Bank examples.
- Avoid common UML mistakes, especially over-detail, mixed abstraction and confusing UML with process or enterprise-architecture modelling.

### Required models and artefacts

- FIG-04-01: UML use case diagram for online store returns
- FIG-04-02: UML class diagram for online store order concepts
- FIG-04-03: UML component diagram for online store order handling
- FIG-04-04: UML sequence diagram for Horizon Bank payment submission
- FIG-04-05: UML activity diagram for payment validation
- FIG-04-06: UML state machine diagram for payment instruction lifecycle
- FIG-04-07: UML deployment diagram for Horizon Bank payments runtime

### Worked examples

- Online order
- Customer onboarding
- Payment execution

### Source requirements

- `[OMG-UML]` supports UML 2.5.1 terminology and diagram taxonomy.
- Chapter guidance is the author's practical interpretation for beginner architecture work.
- Diagrams are original teaching examples and must not reproduce OMG specification diagrams.

## manuscript/part-02-modelling-languages/05-c4-model.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- Explain the purpose of the C4 model in plain language.
- Distinguish a person, software system, container and component.
- Choose between System Context, Container, Component, Code, Dynamic, Deployment and System Landscape views.
- Read a C4 diagram without confusing abstraction levels.
- Avoid the common mistake of treating a C4 container as a Docker container.
- Apply C4 to both a simple online store and a Horizon Bank payments platform.

### Required models and artefacts

- C4 System Context
- C4 Container
- C4 Component
- C4 Dynamic
- C4 Deployment
- C4 System Landscape

### Worked examples

- Simple Online Store system context and container views
- Simple Online Store API component view
- Horizon Bank payments platform container, dynamic and deployment views
- Horizon Bank system landscape view

### Source requirements

- `[C4-OFFICIAL]` supports C4 terminology and diagram types.
- `[STRUCTURIZR-C4]` supports practical tooling and diagrams-as-code context.
- `[C4-PLANTUML-2.9.0]` supports the local rendering dependency used for figures.

## manuscript/part-02-modelling-languages/06-bpmn.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- Explain what Business Process Model and Notation (BPMN) is and where it helps architecture work.
- Read common BPMN symbols without confusing process flow, message exchange and system structure.
- Distinguish events, activities, gateways, sequence flows, message flows, pools and lanes.
- Choose between a BPMN process diagram, a BPMN collaboration diagram and nearby alternatives such as UML activity diagrams.
- Apply BPMN to the Simple Online Store and Horizon Bank examples.
- Avoid common BPMN mistakes, especially over-detail, unclear ownership and mixing process models with software structure diagrams.

### Required models and artefacts

- FIG-06-01: BPMN process diagram for online store order fulfilment
- FIG-06-02: BPMN collaboration diagram for Horizon Bank customer onboarding
- FIG-06-03: BPMN exception and timer collaboration for Horizon Bank payment repair

### Worked examples

- Order fulfilment
- Customer onboarding
- Cross-border payment

### Source requirements

- `[OMG-BPMN]` supports BPMN 2.0.2 terminology and notation.
- `[BPMN-TOOL-GUIDANCE-2026]` supports practical BPMN modelling tool guidance.
- Chapter guidance is the author's practical interpretation for beginner architecture work.
- Diagrams are original teaching examples and must not reproduce OMG specification diagrams.

## manuscript/part-02-modelling-languages/07-archimate.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- Explain what ArchiMate is and where it helps enterprise architecture work.
- Read basic ArchiMate 4 notation across strategy, business, application, technology, motivation and migration views.
- Distinguish ArchiMate from The Open Group Architecture Framework (TOGAF), C4 and Business Process Model and Notation (BPMN).
- Reuse the same ArchiMate model concepts across several stakeholder views.
- Apply ArchiMate ideas to the Simple Online Store and Horizon Bank examples.
- Avoid common ArchiMate mistakes, especially over-large diagrams, mixed abstraction and weak relationship semantics.

### Required models and artefacts

- FIG-07-01: Retail banking capability map, specification approved, source created and rendered for review
- FIG-07-02: Horizon Bank layered architecture view, specification approved, source created and rendered for review
- FIG-07-03: Horizon Bank application cooperation view, specification approved, source created and rendered for review
- FIG-07-04: Horizon Bank technology view, specification approved, source created and rendered for review
- FIG-07-05: Horizon Bank motivation view, specification approved, source created and rendered for review
- FIG-07-06: Horizon Bank implementation and migration view, specification approved, source created and rendered for review

### Worked examples

- Retail bank capability map
- Horizon Bank customer onboarding architecture

### Source requirements

- `[OPEN-GROUP-ARCHIMATE-4]` supports the current ArchiMate 4 version, terminology and public release changes.
- `[OPEN-GROUP-ARCHIMATE-3.2]` remains a historical source note only and is not the current normative source for this chapter.
- `[ARCHIMATE-TOOL-GUIDANCE-2026]` supports practical ArchiMate modelling tool guidance.
- Chapter guidance is the author's practical interpretation for beginner architecture work.
- Diagrams are original teaching examples and must not reproduce The Open Group specification diagrams.

## manuscript/part-02-modelling-languages/08-data-modelling.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- Explain why data often needs its own models alongside process, software and enterprise architecture views.
- Distinguish conceptual, logical and physical data models.
- Read a simple entity relationship diagram (ERD), including entities, attributes, keys, cardinality and optionality.
- Distinguish an ERD from a data flow diagram (DFD), a data lineage view and a lifecycle view.
- Decide when to use canonical, shared or local data models.
- Apply data modelling ideas to the Simple Online Store and Horizon Bank examples.
- Avoid common data modelling mistakes, especially mixing business meaning, database design and process flow in one view.

### Required models and artefacts

- FIG-08-01: Online Store conceptual data model, specification created, source created and rendered for review.
- FIG-08-02: Online Store logical ERD, specification created, source created and rendered for review.
- FIG-08-03: Online Store relational order implementation model, specification created, source created and rendered for review.
- FIG-08-04: Online Store order data flow, specification created, source created and rendered for review.
- FIG-08-05: Horizon Bank payment data lineage, specification created, source created and rendered for review.
- FIG-08-06: Horizon Bank payment instruction data lifecycle, specification created, source created and rendered for review.

### Worked examples

- Online customer, basket, order, product, payment and shipment data.
- Horizon Bank payment data movement, screening, posting and reporting lineage.

### Source requirements

- `[CHEN-ER-1976]` supports the entity, relationship and attribute basis for ER modelling.
- `[CODD-RELATIONAL-1970]` supports the separation between logical relational thinking and physical storage detail.
- `[W3C-PROV-DM-2013]` supports provenance and lineage concepts such as origin, activity and responsible agent.
- `[DAMA-DMBOK2-2017]` provides practitioner context for wider data management, data modelling and lifecycle concerns.
- `[DEMARCO-STRUCTURED-ANALYSIS-1979]` supports DFDs as a structured analysis technique.
- Chapter guidance is the author's practical interpretation for beginner architecture work.
- Diagrams are original teaching examples and do not reproduce source diagrams.

## manuscript/part-02-modelling-languages/09-decision-modelling.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- Explain why repeatable business decisions should often be modelled separately from process flow.
- Distinguish a policy, business rule, decision, decision logic, decision result and downstream action.
- Read a simple decision table, decision tree and Decision Model and Notation (DMN) Decision Requirements Diagram (DRD).
- Distinguish the decision requirements level from the decision logic level.
- Explain the basic structure of a DMN decision table, including hit policy, input clauses, unary tests, output clauses, rules and annotations.
- Recognise common DMN hit policies and why they matter.
- Understand beginner-level Friendly Enough Expression Language (FEEL) examples for comparisons, ranges, lists, strings and dates.
- Decide when to use DMN with Business Process Model and Notation (BPMN).
- Avoid common decision modelling mistakes, especially hiding process sequence inside decision logic.

### Required models and artefacts

- FIG-09-01: Online Store Delivery Decision Table, specification created, PlantUML source created and rendered for review.
- FIG-09-02: Online Store Product Eligibility Decision Tree, specification created, PlantUML source created and rendered for review.
- FIG-09-03: Horizon Bank Payment Routing DRD, specification created, PlantUML source created and rendered for review.
- FIG-09-04: BPMN and DMN Responsibility Split, specification created, PlantUML source created and rendered for review.

### Worked examples

- Online Store delivery decision.
- Online Store product eligibility decision tree.
- Horizon Bank payment routing decision.
- BPMN and DMN split for payment handling.

### Source requirements

- `[OMG-DMN-1.5]` is the current formal Object Management Group source for DMN terminology and notation.
- OMG currently lists later beta material, but beta material is informational and not the formal compliance baseline for this chapter.
- `[CAMUNDA-DMN-1.3-DOCS-2026]` supports the practical tooling caution that current Camunda documentation describes DMN 1.3 modelling.
- `[TRISOTECH-DMN-DOCS-2026]` supports practical tooling guidance for Trisotech's DMN-oriented modelling environment.
- Chapter guidance distinguishes official DMN terminology from the author's practical beginner recommendations.
- Diagrams and examples are original teaching material and do not reproduce OMG, Camunda or Trisotech diagrams.

## manuscript/part-02-modelling-languages/10-domain-event-modelling.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- Explain domain models, Domain-Driven Design (DDD), bounded contexts, domain events and event-driven architecture in plain language.
- Distinguish strategic DDD from tactical DDD.
- Identify the architecture question answered by a domain model, context map, EventStorming board, event flow and event catalogue.
- Distinguish a domain event from a command, technical notification, integration event and database change.
- Use simple examples to identify entities, value objects, aggregates, aggregate roots, repositories, domain services, commands, events, policies and read models.
- Recognise runtime concerns in event-driven architecture, including duplicate events, idempotency, ordering, retries, replay and schema compatibility.
- Explain how event-driven architecture differs from Event Sourcing and Command Query Responsibility Segregation (CQRS).
- Review domain and event models for unclear language, missing ownership, weak boundaries and over-technical detail.

### Required models and artefacts

- FIG-10-01: Online Store Order Domain Model, specification created, PlantUML source created and rendered for review.
- FIG-10-02: Online Store Bounded Context Map, specification created, PlantUML source created and rendered for review.
- FIG-10-03: Horizon Bank Payment EventStorming Board, specification created, PlantUML source created and rendered for review.
- FIG-10-04: Horizon Bank Payment Event Flow, specification created, PlantUML source created and rendered for review.

### Worked examples

- Simple Online Store Ordering bounded context.
- Simple Online Store bounded-context map.
- Horizon Bank payment and fraud domains.
- Horizon Bank `PaymentPosted` event-catalogue entry.

### Source requirements

- `[DDD-REFERENCE-2015]` is the primary source for DDD vocabulary used in this chapter.
- `[EVENTSTORMING-BRANDOLINI-2026]` is the primary source for EventStorming provenance and method framing.
- `[CNCF-CLOUDEVENTS-1.0.2]` is the verified CloudEvents source for event envelope terminology.
- `[ASYNCAPI-3.1.0]` is the verified AsyncAPI source for message-driven application programming interface (API) contract terminology.
- `[DOMAIN-EVENT-TOOL-GUIDANCE-2026]` supports practical tooling guidance for Context Mapper, Miro or physical workshop boards, PlantUML, diagrams.net, AsyncAPI Studio, AsyncAPI CLI and EventCatalog.
- Chapter guidance distinguishes primary terminology, official specifications and the author's practical beginner recommendations.

## manuscript/part-02-modelling-languages/11-infrastructure-deployment-modelling.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- Explain infrastructure, deployment, runtime environment, network topology, cloud deployment, Kubernetes deployment, availability, resilience, disaster recovery and observability in plain language.
- Identify the architecture question answered by a deployment diagram, network topology, cloud architecture view, Kubernetes view, environment view, resilience view and observability view.
- Distinguish logical deployment from physical infrastructure detail.
- Recognise when to use Unified Modeling Language (UML) deployment diagrams, C4 deployment diagrams, cloud views, Kubernetes views and network topology diagrams.
- Review infrastructure and deployment models for unclear boundaries, missing dependencies, mixed abstraction, weak recovery assumptions and operational gaps.
- Apply the ideas to both the Simple Online Store and Horizon Bank examples.

### Required models and artefacts

- FIG-11-01: Online Store UML Deployment View, specification created, PlantUML source created and rendered for review.
- FIG-11-02: Online Store Network Topology View, specification created, PlantUML source created and rendered for review.
- FIG-11-03: Online Store Kubernetes Deployment View, specification created, PlantUML source created and rendered for review.
- FIG-11-04: Horizon Bank Hybrid Infrastructure and Placement View, specification created, PlantUML source created and rendered for review.
- FIG-11-05: Horizon Bank Payment Resilience View, specification created, PlantUML source created and rendered for review.
- FIG-11-06: Horizon Bank Payment Observability View, specification created, PlantUML source created and rendered for review.

### Worked examples

- Simple Online Store production deployment.
- Simple Online Store network topology.
- Simple Online Store Kubernetes deployment.
- Horizon Bank hybrid payment deployment.
- Horizon Bank payment resilience and recovery view.
- Horizon Bank payment observability view.

## manuscript/part-02-modelling-languages/12-security-modelling.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- Explain security viewpoints, trust boundaries, authentication, access authorisation, threat modelling, STRIDE, attack trees, threat-model Data Flow Diagrams (DFDs), control mapping, privacy modelling and data classification in plain language.
- Identify the architecture question answered by each security model.
- Distinguish authentication from access authorisation, access authorisation from business approval, and business approval from payment-provider authorisation.
- Connect assets, security objectives, threat scenarios, controls, evidence and residual risk.
- Review simple security models for missing assets, unclear trust assumptions, weak access decisions, hidden data movement and vague mitigations.
- Apply security modelling to both the Simple Online Store and Horizon Bank examples.

### Required models and artefacts

- FIG-12-01: Online Store Trust Boundary View, source created, SVG exported and PNG preview rendered for review.
- FIG-12-02: Online Store Customer Authentication Sequence, source created, SVG exported and PNG preview rendered for review.
- TABLE-12-01: Horizon Bank Payment Action Access-Control Matrix, manuscript table. It replaces the retired planned figure `FIG-12-03`.
- FIG-12-04: Horizon Bank Payment Threat-Model DFD, source created, SVG exported and PNG preview rendered for review.
- FIG-12-05: Horizon Bank Payment Attack Tree, source created, SVG exported and PNG preview rendered for review.

### Worked examples

- Simple Online Store customer login and checkout.
- Horizon Bank outgoing retail payment access decisions.
- Horizon Bank payment threat review, privacy review and control mapping.

### Source requirements

- `[NIST-CSF-2.0]` supports the connection between security modelling and broader cybersecurity risk management.
- `[NIST-SP-800-207]` supports trust, identity and explicit access-decision guidance drawn from zero trust architecture.
- `[NIST-SP-800-53R5]` supports security and privacy control mapping as control-catalogue context, not as a universal mandatory baseline.
- `[NIST-PRIVACY-FRAMEWORK-1.0]` supports privacy risk framing and the distinction between security and privacy concerns.
- `[OWASP-THREAT-MODELLING-2026]` supports the threat-modelling workflow and the use of DFDs with trust boundaries.
- `[OWASP-ASVS-5.0.0]` supports application security verification framing for identity, authentication, access control and data protection.
- `[OWASP-AUTH-CHEATSHEETS-2026]` supports authentication, session-management and authorisation review concerns.
- `[MICROSOFT-STRIDE-2026]` supports the six STRIDE threat categories.
- `[SCHNEIER-ATTACK-TREES-1999]` supports attack-tree roots, branches and AND/OR path semantics.

## manuscript/part-02-modelling-languages/13-other-modelling-approaches.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- Explain SysML, capability maps, value streams, application landscapes, integration landscapes, roadmaps, heat maps, Wardley maps and Architecture Decision Records (ADRs) in plain language.
- Identify the architecture question each approach answers.
- Select an appropriate specialised model for a realistic situation.
- Distinguish formal standards from practitioner techniques and local conventions.
- Recognise common misuse and review each model critically.
- Apply the approaches to the Simple Online Store and Horizon Bank examples.

### Required models and artefacts

- FIG-13-01: Online Store SysML-style Requirement Traceability View (PlantUML source), SVG export and PNG preview created for review.
- FIG-13-02: Horizon Bank Customer Onboarding Value Stream (Draw.io source), SVG export and PNG preview created for review.
- FIG-13-03: Horizon Bank Application Landscape Map (Draw.io source), SVG export and PNG preview created for review.
- FIG-13-04: Horizon Bank Platform Evolution Roadmap (Draw.io source), SVG export and PNG preview created for review.
- FIG-13-05: Horizon Bank Capability Heat Map (Draw.io source), SVG export and PNG preview created for review.
- FIG-13-06: Horizon Bank Payment Modernisation Wardley Map (Draw.io source), SVG export and PNG preview created for review.

### Worked examples

- Simple Online Store requirement traceability for checkout security and order fulfilment.
- Horizon Bank customer onboarding value stream.
- Horizon Bank application and integration landscape.
- Horizon Bank platform evolution roadmap and capability heat map.
- Horizon Bank payment modernisation Wardley map.

### Source requirements

- `[OMG-SYSML-2.0]` supports current SysML version, purpose and systems-modelling scope.
- `[OPEN-GROUP-ARCHIMATE-4]` supports formal enterprise architecture concepts used when explaining capabilities, value streams, implementation and migration views.
- `[OPEN-GROUP-BIZARCH-GUIDES-2022]` supports public official guide metadata for business capability and value-stream modelling.
- `[C4-OFFICIAL]` supports system landscape framing where the landscape concern is software-system relationships.
- `[WARDLEY-MAPS-OFFICIAL-2026]` supports Wardley map provenance, purpose and licence notes.
- `[NYGARD-ADR-2011]` supports lightweight ADR practice and decision-log structure.
- `[AUTHOR-HEAT-MAP-CONVENTIONS-2026]` records the local Chapter 13 heat-map scoring and legend convention.

## manuscript/part-03-diagram-selection/14-business-strategy-capabilities.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- Separate plain-language strategy words from the formal ArchiMate concepts they map to.
- Record drivers, goals and genuinely measurable outcomes, keeping a goal distinct from its outcome.
- Read a capability map, use capability levelling, and explain why a capability is not a process, an organisation unit, an application or a project.
- Cross-map a value stream to the capabilities that enable each stage.
- Keep strategic importance, current condition, current funding and proposed priority as separate ideas on a heat map.
- Trace a driver through a goal, outcome and capability to a funded change, using stable identifiers.
- Select and combine strategy and capability models for a realistic situation, and review them critically.

### Worked examples

- Simple Online Store strategy for a single goal, its enabling capability and one change.
- Horizon Bank onboarding and payments strategy traced from four drivers through goals, measurable outcomes and capabilities to two funded work packages.

## manuscript/part-03-diagram-selection/15-business-processes.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- Explain the difference between a value stream, a process architecture, a process model and a system behaviour flow.
- Choose between a BPMN process diagram, a BPMN collaboration diagram, a UML activity diagram, a responsibility view and a value stream.
- Select the right level of process detail for strategy, architecture, analysis and operational review.
- Show responsibility, hand-offs, exceptions, controls and metrics without turning one diagram into everything.
- Trace process models back to capabilities and forward to software, data, integration and decision models.
- Review a process model critically for scope, audience, ownership, abstraction, exceptions and common misuse.

### Worked examples

- Simple Online Store return handling and order fulfilment.
- Horizon Bank onboarding, payment repair and payment validation.

### Source requirements

- `[OMG-BPMN]` supports BPMN 2.0.2 terminology for process, collaboration, events, activities, gateways, sequence flows, message flows, pools and lanes.
- `[OMG-UML]` supports UML 2.5.1 activity diagram terminology at the diagram-type level reused from Chapter 4.
- `[OMG-DMN-1.5]` supports the separation of repeatable decision logic from process flow when the chapter discusses BPMN with Decision Model and Notation (DMN).
- `[OPEN-GROUP-BIZARCH-GUIDES-2022]` supports the value-stream framing reused from Chapters 13 and 14.
- Chapter guidance is the author's practical interpretation for beginner architecture work.
- Existing source notes are sufficient for this draft; no new source note is required.

## manuscript/part-03-diagram-selection/16-software-structure.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- Explain why software structure needs several views rather than one all-purpose diagram.
- Choose between system landscape, system context, container, component, package, class, dependency and deployment views.
- Distinguish a business capability, business process, software system, container, component, package, class and deployment node.
- Separate logical software responsibility from physical runtime placement.
- Use the Simple Online Store and Horizon Bank examples to select a useful first view.
- Review a software-structure view for audience, boundary, abstraction, dependencies, source support and common misuse.

### Worked examples

- Simple Online Store software-structure choices.
- Horizon Bank software-structure choices for digital onboarding and payments.

### Source requirements

- `[C4-OFFICIAL]` supports the C4 software-structure hierarchy and the system landscape, system context, container, component and code-level framing reused from Chapter 5.
- `[OMG-UML]` supports UML package, class, component and deployment terminology reused from Chapter 4.
- Chapter guidance distinguishes source-supported notation concepts from the author's practical recommendations about when to choose each view.
- Existing source notes are sufficient for this chapter; no new source note is required.

## manuscript/part-03-diagram-selection/17-user-system-interaction.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- Explain why interaction modelling needs several views rather than one all-purpose
  diagram.
- Choose between use case diagrams, user journeys, service blueprints, wireframes,
  screen flows, sequence diagrams, C4 dynamic views, BPMN collaborations, activity
  diagrams, state machines and application programming interface (API) interaction
  views.
- Distinguish user experience, business process, software runtime collaboration and
  object lifecycle questions.
- Use the Simple Online Store and Horizon Bank examples to select a useful first
  interaction view.
- Review an interaction view for actor clarity, boundary, sequence, channel,
  responsibility, state, abstraction and common misuse.

### Worked examples

- Simple Online Store customer return and checkout interaction choices.
- Horizon Bank digital onboarding and payment interaction choices.

## manuscript/part-03-diagram-selection/18-integration-runtime-behaviour.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- Explain why integration modelling needs more than one view.
- Choose between integration context views, application programming interface (API)
  interaction views, message-flow views, Unified Modeling Language (UML) sequence
  diagrams, C4 dynamic views, event-flow views, data-flow views and interface
  catalogues.
- Distinguish synchronous request-response, asynchronous messaging, event publication,
  queues, retries, timeout handling and later status updates.
- Use the Simple Online Store and Horizon Bank examples to select useful integration
  views.
- Review integration and runtime behaviour models for ownership, direction, failure
  behaviour, data responsibility and operational risk.

## manuscript/part-03-diagram-selection/19-data-architecture.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- distinguish conceptual, logical and physical data views;
- choose between an entity relationship diagram (ERD), data flow diagram (DFD), data
  lineage view, lifecycle view, ownership matrix and catalogue;
- explain how master data and reference data differ from ordinary transaction data;
- make ownership, stewardship, privacy, retention and data-quality implications visible;
- combine a small set of views for the Simple Online Store and Horizon Bank; and
- review a data architecture model for clarity, traceability and appropriate detail.

### Worked examples

- Simple Online Store order data.
- Horizon Bank payment and party data.

## manuscript/part-03-diagram-selection/20-infrastructure-deployment.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- explain what each infrastructure and deployment view answers in plain language;
- distinguish logical runtime placement from physical implementation detail;
- select an appropriate view for cloud, network, Kubernetes, environment, availability,
  recovery or ownership questions;
- combine focused views without mixing application, process, security and infrastructure
  concerns unnecessarily; and
- review infrastructure and deployment models critically using the Simple Online Store
  and Horizon Bank examples.

### Worked examples

- Simple Online Store production readiness.
- Horizon Bank payment recovery design.

## manuscript/part-03-diagram-selection/21-security-architecture.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- explain the question answered by each security view;
- distinguish authentication, access authorisation and business approval;
- select views for trust boundaries, threats, controls, privacy and monitoring;
- connect threats and controls to assets, flows, owners and evidence; and
- review a small, coherent security model set for the Simple Online Store or Horizon
  Bank.

### Worked examples

- Simple Online Store support-access exercise.
- Horizon Bank payment-release security review.

## manuscript/part-03-diagram-selection/22-transformation-migration.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- distinguish current, transition and target architecture states;
- select views for gaps, roadmaps, dependencies, migration waves, cutover, decommissioning, benefits and risks;
- show uncertainty without presenting an architecture roadmap as a guaranteed delivery commitment;
- connect change items to owners, evidence and review points; and
- review a coherent transformation model set for the Simple Online Store or Horizon Bank.

### Required models and artefacts

- `FIG-22-01`: Choosing the Right Transformation and Migration View, specification, PlantUML source, Scalable Vector Graphics (SVG) export and Portable Network Graphics (PNG) review preview completed.

### Worked examples

- Horizon Bank payment modernisation model set.
- Simple Online Store fulfilment migration exercise.

## manuscript/part-03-diagram-selection/23-decisions-business-rules.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- distinguish policy, business rule, decision, decision logic, decision result and process action;
- choose among a decision table, decision tree, Decision Requirements Diagram (DRD), Business Process Model and Notation (BPMN) view, Architecture Decision Record (ADR) and trade-off matrix;
- connect decision authority, inputs, logic, results, implementation and evidence without duplicating rules; and
- review a decision model set for clarity, ownership and traceability.

### Required models and artefacts

- `FIG-23-01`: Choosing the Right Decision and Business-Rule Artefact, specification, PlantUML source, Scalable Vector Graphics (SVG) export and Portable Network Graphics (PNG) review preview completed.

### Worked examples

- Simple Online Store delivery-option decision.
- Horizon Bank payment-repair decision exercise.

## manuscript/part-04-architecture-lifecycle/24-discovery-problem-definition.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- frame an architecture problem without assuming its solution;
- identify stakeholders, concerns, scope, constraints and assumptions;
- select focused current-state, capability and process discovery models;
- assemble a proportionate discovery model set and evidence pack; and
- judge whether the work is ready to proceed, needs another discovery loop or should stop.

### Required models and artefacts

- `FIG-24-01`: Discovery Evidence and Recommended Model Set, specification, PlantUML source, Scalable Vector Graphics (SVG) export and Portable Network Graphics (PNG) review preview completed.

### Worked examples

- Simple Online Store checkout-delay discovery.
- Horizon Bank customer-onboarding discovery.

## manuscript/part-04-architecture-lifecycle/25-requirements-analysis.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- distinguish stakeholder needs, functional requirements, quality attributes, constraints and assumptions;
- express behaviour through scenarios, use cases and process models;
- make quality expectations measurable;
- trace needs to requirements, models, decisions and verification evidence;
- prioritise requirements without disguising uncertainty; and
- assemble a proportionate analysis model set and assess its readiness for solution design.

## manuscript/part-04-architecture-lifecycle/26-solution-design.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- identify architectural drivers and compare credible solution options;
- assign responsibilities to clear boundaries without assuming a mandatory method;
- connect interaction, data, security and deployment views;
- explain how quality attributes influence design choices;
- record significant choices in an Architecture Decision Record (ADR);
- trace requirements through design responses to planned evidence; and
- assemble a proportionate model set and assess readiness for detailed design.

## manuscript/part-04-architecture-lifecycle/27-detailed-design-implementation.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- refine architectural responsibilities into implementable components;
- specify application programming interface (API) and event contracts at useful depth;
- connect physical data, security, deployment and observability design;
- keep implementation evidence traceable in a repository;
- use ADRs when implementation reveals a significant choice; and
- assess readiness for architecture review without claiming that design is frozen.

## manuscript/part-04-architecture-lifecycle/28-architecture-review.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- choose an appropriate review type and time;
- define scope, stakeholders, questions and evidence;
- review functional fit and important quality attributes;
- distinguish a risk, decision, action and exception;
- reach a proportionate outcome without claiming certainty; and
- follow findings through implementation and operations.

## manuscript/part-04-architecture-lifecycle/29-operations-support.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- define operational readiness and service ownership;
- select a small operational model set;
- distinguish telemetry, indicators, objectives, alerts and dashboards;
- model incidents, problems, changes, recovery and reconciliation; and
- use operational feedback to revise architecture deliberately.

## manuscript/part-04-architecture-lifecycle/30-change-migration.md

### Reader outcomes

By the end of this chapter, you should be able to:

- turn a change trigger into a scoped migration intake;
- relate current, transition and target architecture;
- group dependencies into migration waves with entry and exit criteria;
- plan data movement, reconciliation, cutover, fallback and decommissioning;
- assess readiness across technology, people, operations and governance; and
- use post-change evidence to revise models, risks and expected benefits.

## manuscript/part-05-bian-case-study/31-bian-essentials.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- explain why BIAN provides a banking reference architecture;
- distinguish Service Landscape, Business Area, Business Domain, Service Domain, Business Scenario and Service Operation;
- explain why a Service Domain is not automatically a microservice, application or team;
- combine BIAN with ArchiMate, Business Process Model and Notation (BPMN), C4, Unified Modeling Language (UML), Decision Model and Notation (DMN) and data models;
- assess a proposed Horizon Bank mapping by evidence, status and confidence.

### Drafting notes

- The prose is catalogue-backed. Exact Horizon Bank Service Domain mappings remain intentionally pending in `bian-mapping-register.md` and must be completed through the Chapter 49 governance method.
- `FIG-31-01` now has editable source and an SVG export; final diagram approval remains with the author.

### Completion checklist

- [x] BIAN's role and limits are explained.
- [x] Core BIAN concepts are separated from bank-owned concepts.
- [x] The many-to-many implementation principle is explicit.
- [x] The case-study method uses governed Horizon Bank IDs.
- [x] Unverified BIAN candidates remain visibly unverified.
- [x] `FIG-31-01` source and SVG export implement the author-approved specification.

### Planned chapter structure

The chapter first explains the reference architecture, then separates it from Horizon Bank's bank-owned model, and finally applies a repeatable traceability method.

### Required models and artefacts

- BIAN 14.0 source notes
- the governed Horizon Bank catalogues
- the candidate BIAN mapping register
- the `FIG-31-01` specification

### Worked examples

- Horizon Bank payment-initiation traceability thread

## manuscript/part-05-bian-case-study/32-how-a-bank-works.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- describe the main customer segments, product families and enterprise functions of a full-service bank;
- explain, at a conceptual level, how interest, fees, capital, liquidity and risk affect architecture;
- distinguish customer, product, transaction, case, accounting and reporting lifecycles;
- explain why channels, processors, customer, risk, finance, integration and data platforms have different responsibilities;
- identify critical operations and their people, technology and third-party dependencies.

### Drafting notes

- The chapter uses a qualitative full-bank model. Jurisdiction-specific capital, liquidity, accounting, recovery and service thresholds remain intentionally outside the fictional baseline.
- `FIG-32-01` now has editable source and an SVG export; final diagram approval remains with the author.

### Completion checklist

- [x] The governed Horizon Bank scope, segments, products and legal entities are explicit.
- [x] Interest, fees, capital, liquidity and risk are explained at a conceptual level.
- [x] Customer, product, agreement, transaction, case, accounting and reporting lifecycles are separated.
- [x] Application families have distinct responsibilities.
- [x] Both worked examples use governed IDs and include controls and reconciliation.
- [x] Critical operations include people, information, technology and third parties.
- [x] `FIG-32-01` source and SVG export implement the author-approved specification.

### Planned chapter structure

The chapter moves from customer and commercial purpose through products, financial mechanics, operating responsibilities, lifecycles, applications and critical operations.

### Required models and artefacts

- the Horizon Bank profile, assumptions, legal-entity, segment, product and business-line catalogues
- the full-service bank operating-model and lifecycle-view specifications
- the critical-operation, application, interface, control and reconciliation catalogues

### Worked examples

- Horizon Bank deposit-interest posting
- Horizon Bank time-critical payment

## manuscript/part-05-bian-case-study/33-enterprise-business-architecture.md

### Reader outcomes

By the end of this chapter, the reader should be able to distinguish stakeholder outcomes, value streams, capabilities, processes, products and organisation; navigate Horizon Bank's business coverage; and explain how ownership and candidate BIAN mappings are recorded.

### Drafting notes

- The business-domain, capability, process, product and organisation catalogues now provide the governed baseline required by this chapter. Exact BIAN mappings and country-specific product variants remain explicit gaps.
- `FIG-33-01` now has editable source and an SVG export; final diagram approval remains with the author.

### Completion checklist

- [x] Stakeholder outcomes, value streams, domains, capabilities, processes, products and organisation are distinguished.
- [x] The whole-bank domain portfolio is represented with governed IDs.
- [x] Product hierarchy and cards boundary decisions are explicit.
- [x] Process and capability hierarchies use the controlled catalogues.
- [x] Ownership types and candidate BIAN status are explicit.
- [x] Customer and transaction threads are catalogue-backed.
- [x] `FIG-33-01` source and SVG export implement the author-approved specification.

### Planned chapter structure

The chapter establishes modelling distinctions, introduces the governed portfolio, explains how to navigate it and demonstrates two cross-catalogue traces.

### Required models and artefacts

- controlled business-line, segment, product and value-stream catalogues
- hierarchical business-domain, capability, process and organisation catalogues
- ownership and candidate BIAN mapping records
- the `FIG-33-01` specification

### Worked examples

- Horizon Bank customer-management architecture thread
- Horizon Bank transaction-execution architecture thread

## manuscript/part-05-bian-case-study/34-application-integration-landscape.md

### Reader outcomes

By the end of this chapter, you should be able to:

- distinguish a capability, logical application, deployable service and technology platform;
- navigate a realistic full-bank application portfolio without reducing it to a few core systems;
- distinguish engagement, orchestration, record, processing, insight and control responsibilities;
- select an integration style from the business timing, ownership and failure semantics;
- trace a customer or transaction outcome across applications, interfaces, external networks and operational controls;
- review lifecycle, authority, resilience and rationalisation decisions without assuming that one Banking Industry Architecture Network (BIAN) Service Domain equals one application.

### Drafting notes

- `FIG-34-01` has editable source and an SVG export; final diagram approval remains with the author.
- Enterprise-support logical applications and physical deployment relationships remain governed gaps, not implied coverage.

### Completion checklist

- [x] All 90 governed logical applications are represented in the portfolio index.
- [x] All seven governed interface types and their catalogue counts are explained.
- [x] All 17 external-network classes are represented without fabricated providers or memberships.
- [x] Authority, orchestration, processing, insight and platform roles are distinguished.
- [x] Onboarding and cross-border-payment traces use exact governed IDs.
- [x] Current and target states, rationalisation and operational dependencies are covered.
- [x] BIAN is not treated as an application or microservice decomposition.
- [x] Diagram production is explicitly deferred under the specification-first workflow.

### Planned chapter structure

The chapter starts with the application boundary, covers the complete portfolio and integration estate, and then demonstrates how to navigate it through end-to-end traces.

### Worked examples

- Customer onboarding across channel, identity, party, workflow, screening and evidence responsibilities
- A cross-border payment across initiation, control, foreign exchange, clearing, correspondent banking, settlement and reconciliation

## manuscript/part-05-bian-case-study/35-information-data-architecture.md

### Reader outcomes

By the end of this chapter, you should be able to:

- distinguish conceptual, logical and physical data models;
- navigate the bank's 20 governed data domains and 25 qualified authority decisions;
- distinguish a source record, working copy, authoritative record, consolidated view and analytical publication;
- qualify authority by purpose, lifecycle, legal entity and effective time;
- trace operational information through accounting, reconciliation, analytics and reporting;
- review identifiers, provenance, quality, protection, retention and correction paths;
- explain why the BIAN Business Object Model can inform semantic comparison but is not a physical bank database design.

### Drafting notes

- `FIG-35-01` has editable source and an SVG export; final diagram approval remains with the author.
- Attribute-level authority, jurisdiction variants and several explicit event consumers remain governed gaps.

### Completion checklist

- [x] All 20 governed data domains are represented.
- [x] All 25 authority records are represented and authority is qualified.
- [x] Conceptual, logical and physical models are distinguished.
- [x] Operational, accounting, reconciliation, analytical and reporting responsibilities are connected.
- [x] Deposit-interest and cross-border-payment lineages use governed IDs.
- [x] Identifiers, effective time, provenance, protection and retention are covered.
- [x] BIAN semantics are not presented as a physical schema.
- [x] Diagram production is deferred under the specification-first workflow.

### Planned chapter structure

The chapter moves from meaning and model level to authority, movement, quality, control and two end-to-end information traces.

### Worked examples

- Deposit-interest lineage from governed terms and balances to customer communication and the general ledger
- Cross-border-payment lineage from instruction through settlement, accounting, reconciliation and reporting

## manuscript/part-05-bian-case-study/36-technology-security-resilience.md

### Reader outcomes

By the end of this chapter, you should be able to:

- distinguish logical application, technology classification, physical deployment and operating views;
- navigate all 30 technology and resilience classifications and 20 critical operations;
- classify placement and trust boundaries without assuming that an internal network is trusted;
- separate customer, workforce, service and privileged identity responsibilities;
- connect security controls, observability and incident response to business outcomes;
- distinguish availability, recovery, data-loss tolerance and impact tolerance;
- map a critical operation through people, applications, data, interfaces, external networks and recovery evidence;
- avoid inventing quantitative service targets or treating a BIAN Service Domain as a runtime unit.

### Drafting notes

- `FIG-36-01` has editable source and an SVG export; final diagram approval remains with the author.
- Physical deployment, quantitative impact tolerances, RTOs, RPOs and verified supplier arrangements remain governed gaps.

### Completion checklist

- [x] All 30 governed technology and resilience classifications are represented.
- [x] All 20 critical operations are represented.
- [x] Logical application, classification, deployment and operating views are distinguished.
- [x] Customer, workforce, service and privileged identities are separated.
- [x] Security, delivery, observability, batch and third-party concerns are covered.
- [x] A time-critical payment is traced through business, technology and control dependencies.
- [x] Cyber recovery includes containment, degraded mode, replay, reconciliation and failback.
- [x] No quantitative target or physical topology is fabricated.
- [x] Diagram production is deferred under the specification-first workflow.

### Planned chapter structure

The chapter moves from operating outcomes to technology classes, trust and identity, secure change, observability, critical-operation mapping and dependency-aware recovery.

### Worked examples

- Delivery of `HB-CRIT-02 Make a Time-Critical Payment`
- Recovery of payment service after a material cyber disruption using `HB-SCN-19`

## manuscript/part-05-bian-case-study/37-customer-party-onboarding.md

### Reader outcomes

By the end of this chapter, you should be able to:

- distinguish a party, prospect, customer, relationship and account;
- model onboarding as a long-running business process rather than a single screen or identity check;
- assign responsibilities across channels, customer relationship management, party data, onboarding and financial-crime applications;
- trace decisions, evidence, interfaces, controls and resilience needs through a customer lifecycle;
- explain why a Banking Industry Architecture Network (BIAN) mapping is not an application decomposition.

### Drafting notes

- A customer and party BIAN mapping record remains a shared-catalogue request.
- Detailed jurisdiction rules, evidence schedules and quantitative service targets remain deliberately open.

### Completion checklist

- [x] Party, prospect, customer, relationship and account are distinguished.
- [x] Lead, opportunity and relationship-planning responsibilities are separated from onboarding and identity authority.
- [x] The journey includes decisions, exceptions, servicing and ongoing review.
- [x] Applications, interfaces, data authority, controls, reconciliation and resilience use governed identifiers.
- [x] BIAN is treated as a candidate reference mapping, not a deployable decomposition.
- [x] Jurisdiction-specific obligations and numerical targets remain explicit gaps.
- [x] Diagram production is deferred under the approved specification-first workflow.

### Planned chapter structure

The sections move from customer outcome to process, information, applications, interactions, controls and operation.

## manuscript/part-05-bian-case-study/38-deposits-accounts.md

### Reader outcomes

By the end of this chapter, you should be able to:

- distinguish a deposit product, agreement, account, balance, posting and statement;
- model transaction accounts and term deposits without mixing them with credit facilities;
- allocate account processing, accrual, correspondence, subledger and general-ledger responsibilities;
- trace deposit events through interfaces, accounting consequences, reconciliation and controls;
- identify resilience and transition requirements for an account-processing estate.

### Drafting notes

- Exact deposit BIAN 14.0 object mappings and confidence remain pending in `HB-BIAN-01`.
- Deposit product variants, country rules and accounting policies require later governed expansion.

### Completion checklist

- [x] Transaction accounts and term deposits are covered across their lifecycle.
- [x] Deposits remain separate from the credit value stream.
- [x] Product, agreement, account, balance, posting and statement are distinguished.
- [x] Applications, interfaces, accounting, controls, reconciliations and resilience use governed IDs.
- [x] BIAN mapping remains a versioned candidate rather than an application prescription.
- [x] Jurisdiction rules, quantitative targets and journal details remain explicit gaps.

### Planned chapter structure

The chapter follows the lifecycle from product definition to closure, then connects it to applications, information, accounting, controls and operations.

## manuscript/part-05-bian-case-study/39-lending-credit.md

### Reader outcomes

By the end of this chapter, you should be able to:

- distinguish a credit application, decision, offer, facility, loan and exposure;
- identify what is common across lending and what differs by product and segment;
- allocate origination, decisioning, servicing, accounting and external-information responsibilities;
- trace a lending outcome through interfaces, data authority, controls, reconciliation and resilience;
- explain how lending relates to, but remains distinct from, collateral, limits, collections and recovery.

### Drafting notes

- Exact BIAN 14.0 credit mappings remain pending in `HB-BIAN-03`.
- Product-level policy, model, accounting and jurisdiction rules require governed expansion.

### Completion checklist

- [x] Consumer, mortgage, SME and corporate differences are explicit.
- [x] Application, decision, offer, facility, loan and exposure are distinguished.
- [x] Origination, decisioning, servicing and accounting responsibilities use governed IDs.
- [x] Interfaces, authority, controls, reconciliations and resilience are traced.
- [x] Accounting and prudential concepts are not conflated.
- [x] BIAN remains a candidate reference mapping.

### Planned chapter structure

The chapter starts with common lending concepts, compares portfolio types, then follows origination into servicing, accounting, operation and transition.

## manuscript/part-05-bian-case-study/40-collateral-limits-recovery.md

### Reader outcomes

By the end of this chapter, you should be able to:

- distinguish collateral, security interest, valuation, limit, utilisation and exposure;
- explain why collections, restructuring, recovery and write-off are different lifecycle responsibilities;
- allocate credit-risk responsibilities across applications, data authorities, interfaces and teams;
- trace control, accounting, reconciliation and resilience requirements through distressed credit;
- review whether a target architecture preserves a complete and explainable exposure history.

### Drafting notes

- Exact BIAN 14.0 credit lifecycle mappings remain pending in `HB-BIAN-03`.
- Attribute-level authority, netting, product policy, jurisdiction rules and recovery objectives remain governed gaps.

### Completion checklist

- [x] Limits, utilisation, exposure, collateral and security interest are distinguished.
- [x] Monitoring, collections, restructuring, recovery, write-off and closure are separated.
- [x] Applications, interfaces, authority, events, controls and reconciliations use governed IDs.
- [x] ECL, delinquency and prudential exposure are not conflated.
- [x] Resilience includes queues, evidence, accounting and failback reconciliation.
- [x] BIAN mapping remains candidate and many-to-many.

### Planned chapter structure

The chapter first defines the exposure model, then follows normal monitoring into collections and recovery, and finally connects the lifecycle to accounting, controls, operations and transition.

## manuscript/part-05-bian-case-study/41-payments.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- distinguish initiation, execution, clearing and settlement;
- explain the roles of correspondent banking and payment-related foreign exchange (FX);
- trace an instruction through capabilities, processes, applications, data authorities, interfaces, accounting events, controls and reconciliations;
- choose useful models for payment structure, behaviour and exception handling;
- recognise where network, legal-entity and jurisdiction assumptions remain unresolved; and
- review a payment architecture without assuming that a BIAN Service Domain equals an application or deployable service.

### Drafting notes

- Before formal review, verify exact BIAN 14.0 payment mappings and the applicable network, finality and legal-entity decisions.

### Worked examples

- Horizon Bank cross-border payment with payment-related FX.
- Horizon Bank immediate domestic payment as an exercise alternative.

## manuscript/part-05-bian-case-study/42-cards-acquiring.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- distinguish card issuing, card processing and merchant acquiring;
- trace authorisation, presentment, clearing, settlement, fraud and disputes;
- assign data authority without storing every card concern in one system;
- connect applications to interfaces, accounting events, controls, reconciliations and resilience classes;
- explain why a scheme or processor boundary is not automatically a bank application boundary; and
- identify the models needed for card product, behaviour, data and operational decisions.

### Drafting notes

- Before formal review, verify scheme-specific lifecycles, PCI DSS applicability and exact BIAN 14.0 mappings for the selected legal entities.

### Worked examples

- Horizon Bank card purchase from authorisation through a later dispute.
- Horizon Bank merchant onboarding and funding lifecycle.

## manuscript/part-05-bian-case-study/43-corporate-cash-trade.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- model corporate groups, service structures, mandates and authorised users;
- distinguish account reporting, payment execution and corporate liquidity services;
- explain cash concentration, sweeping, pooling and virtual-account responsibilities without assuming a particular legal arrangement;
- trace a trade-finance instrument from request through closure;
- connect applications, interfaces, data authority, exposure, accounting, reconciliation, control and resilience; and
- apply BIAN as a candidate responsibility mapping rather than a physical solution template.

### Drafting notes

- Before formal review, verify exact BIAN 14.0 candidates and obtain instrument, legal, tax and network decisions for each in-scope legal entity.

### Worked examples

- Horizon Bank corporate cash structure with governed sweep instructions.
- Horizon Bank trade instrument from request through closure.

## manuscript/part-05-bian-case-study/44-wealth-securities-custody.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- distinguish advice, portfolio management, order management, securities processing, custody and asset servicing;
- model client mandate and suitability evidence separately from execution;
- trace orders, allocations, settlement, holdings and corporate actions across applications and external parties;
- identify authoritative records, accounting events, reconciliations and controls;
- explain why client-asset protection and operational resilience require more than a portfolio screen; and
- treat BIAN mappings as verified candidates rather than assumed software boundaries.

### Drafting notes

- Before formal review, verify exact BIAN 14.0 candidates and applicable advice, client-asset, market, custody and tax obligations.

### Worked examples

- Horizon Bank advice and investment-order lifecycle through settlement.
- Horizon Bank custody holding and corporate-action lifecycle.

## manuscript/part-05-bian-case-study/45-treasury-markets-alm.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- explain funding, liquidity, markets, asset and liability management and capital in plain language;
- distinguish treasury ownership from payments, finance and independent risk ownership;
- model treasury decisions from governed positions, assumptions and limits through execution and evidence;
- identify the applications, data authorities, interfaces, accounting events, controls and reconciliations needed for a credible treasury landscape;
- trace a liquidity-shortfall scenario using exact Horizon Bank identifiers; and
- recognise where a BIAN mapping is still unverified rather than inventing a Service Domain equivalence.

### Deferred work

No diagram source is created in this pass. A future treasury position-and-control view requires an author-approved diagram specification. Horizon Bank still needs verified BIAN candidates, product coverage for markets activity, legal-entity decision rights, approved model inventory, market connectivity detail and owner-approved resilience objectives.

### Required models and artefacts

- Governed treasury domain, capability, process, organisation and application records
- Position, interface, accounting-event, reconciliation, control and resilience trace
- Scenario trace for `HB-SCN-15 Manage a Treasury Liquidity Shortfall`

### Worked examples

- Horizon Bank treasury and liquidity-shortfall scenario

## manuscript/part-05-bian-case-study/46-finance-accounting-gl.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- distinguish a business occurrence, an accounting event, a subledger entry and a General Ledger journal;
- explain why subledgers, the General Ledger, reconciliation, tax and reporting need different authorities;
- trace finance processing through Horizon Bank's applications, interfaces, controls and reconciliations;
- model correction, close and attestation without losing the original evidence;
- review reporting lineage from a reported value back to governed sources; and
- identify finance-related BIAN mapping work that remains unverified.

### Deferred work

No diagram source is created in this pass. Horizon Bank still needs a product-accounting rule catalogue, complete subledger inventory, legal-entity close calendar, report inventory, jurisdiction-specific tax and regulatory applicability, verified finance BIAN candidates and owner-approved resilience objectives.

### Required models and artefacts

- Governed finance domain, capability, process, organisation and application records
- Accounting-event chain, reconciliation specifications and report-lineage trace
- Scenario trace for `HB-SCN-16 Close the Books and Submit a Regulatory Return`

### Worked examples

- Horizon Bank financial-close and regulatory-return scenario

## manuscript/part-05-bian-case-study/47-risk-compliance-financial-crime.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- distinguish business ownership of risk from independent oversight and independent assurance;
- separate compliance obligations, customer financial-crime controls, sanctions screening, transaction monitoring, fraud and investigations;
- model cases, alerts, decisions, disclosures, audit findings and legal matters as different governed records;
- trace the applications, data, interfaces, controls and resilience supporting an investigation;
- protect internal-audit independence while enabling controlled information exchange; and
- avoid unsupported regulatory and BIAN claims.

### Deferred work

No diagram source is created in this pass. Horizon Bank still needs jurisdiction-specific obligation and disclosure catalogues, approved risk taxonomy and appetite measures, model inventory, specialist access rules, detailed degraded-control procedures, verified BIAN candidates and owner-approved resilience objectives.

### Required models and artefacts

- Governed risk, compliance, financial-crime, fraud, audit and legal responsibility records
- Application-authority, alert-to-case, evidence, control and resilience traces
- Scenario trace for `HB-SCN-17 Investigate a Financial-Crime Alert`

### Worked examples

- Horizon Bank financial-crime investigation scenario

## manuscript/part-05-bian-case-study/48-channels-workflow-shared-services.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- distinguish a channel from the product applications and records it exposes;
- separate customer identity, employee identity, consent, mandates and transaction authorisation;
- distinguish communications, documents, workflow, rules and cases by lifecycle and authority;
- decide when a shared platform is suitable and when a specialist application should remain separate;
- trace a complaint from channel intake through evidence, decision, communication and recovery; and
- review security, accessibility, privacy and resilience across shared services.

### Deferred work

No diagram source is created in this pass. Horizon Bank still needs approved channel journey variants, accessibility conformance decisions, communications-policy rules, case taxonomies, specialist access models, platform tenant boundaries, delivery-provider inventory, verified BIAN candidates and owner-approved resilience objectives.

### Required models and artefacts

- Governed channel, identity, communication, document, workflow and case records
- Interaction, authority, security, privacy and resilience traces
- Scenario trace for `HB-SCN-18 Resolve a Customer Complaint and Redress Case`

### Worked examples

- Horizon Bank complaint and redress scenario across assisted and digital channels

## manuscript/part-05-bian-case-study/49-bian-mapping-method.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- distinguish semantic alignment from name matching;
- assess a candidate against the purpose, lifecycle and information of a BIAN Service Domain;
- record source, confidence and verification status separately;
- trace a mapping through the complete Horizon Bank architecture;
- recognise when one responsibility needs several BIAN candidates or when one candidate spans several implementations; and
- review a mapping without assuming that a Service Domain is an application, microservice, database or team.

### Deferred work

No diagram source is created in this pass. The mapping register now contains controlled confidence and verification fields. For `HB-BIAN-01` to `HB-BIAN-04`, those fields remain `Pending` and `Unverified`; exact BIAN 14.0 object identifiers, mapping evidence and review decisions are still required before any candidate can advance through formal review.

### Required models and artefacts

- `examples/horizon-bank/bian-mapping-register.md`
- The governed Horizon Bank business, application, information and operating catalogues
- `examples/horizon-bank/scenario-catalogue.md`
- `examples/horizon-bank/coverage-matrix.csv`
- A versioned evidence record for each exact BIAN object assessed

### Worked examples

- `HB-SCN-02 Execute Cross-Border Payment` and candidate `HB-BIAN-02 Payment Responsibility Candidate`

## manuscript/part-05-bian-case-study/50-application-service-team-boundaries.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- distinguish a BIAN Service Domain, logical application, software service, deployment unit and team;
- use business lifecycle, information authority, consistency, security, scale, change and operational factors to propose boundaries;
- recognise valid one-to-many and many-to-one mappings;
- assign business, product, data, control, application-service and operational accountability without inventing one universal owner;
- assess a proposed service split against end-to-end behaviour and failure; and
- avoid a distributed monolith disguised as BIAN alignment.

### Deferred work

No diagram source is created in this pass. Horizon Bank has no governed software-service, deployment-unit or delivery-team catalogue yet. Physical product modules, service contracts, database boundaries, runtime topology, team missions and quantitative workload evidence remain explicit gaps for later design and governance.

### Required models and artefacts

- Governed domain, capability, process and organisation catalogues
- `examples/horizon-bank/applications.md`
- `examples/horizon-bank/interfaces.md`
- Data-domain and system-of-record catalogues
- Control, critical-operation and technology/resilience catalogues
- A boundary decision record with alternatives and consequences

### Worked examples

- Payment initiation, orchestration, clearing, settlement and investigation across `HB-APP-033` to `HB-APP-039`

## manuscript/part-05-bian-case-study/51-apis-events-batch-files.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- select an interaction style from the needs of the business exchange rather than platform preference;
- distinguish a command, event and general asynchronous message;
- define the minimum contract for APIs, events, batch, files and workflow;
- adapt Banking Industry Architecture Network (BIAN) semantics without copying a specification into an unsuitable implementation;
- model external networks as trust, timing and operating boundaries; and
- trace failure, duplicate, correction, recovery and reconciliation behaviour.

### Deferred work

No diagram source is created in this pass. Physical protocols, endpoints, contract repositories, consumer inventories, message schemas, external participant memberships, cryptographic profiles, service objectives and jurisdiction-specific network rules remain governed gaps. Interface records should later link to versioned contract artefacts and test evidence.

### Required models and artefacts

- `examples/horizon-bank/interfaces.md`
- `examples/horizon-bank/external-networks.md`
- Logical application and information-authority catalogues
- Accounting-event, reconciliation, control and critical-operation catalogues
- Versioned API or message contracts and operational ownership records

### Worked examples

- Interaction trace for `HB-SCN-02 Execute Cross-Border Payment`

## manuscript/part-05-bian-case-study/52-deployment-security-resilience-ops.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- distinguish logical application, software service, deployment unit, runtime environment and infrastructure node;
- model deployment placement and trust without assuming that cloud, containers or internal networks are secure by default;
- trace a critical operation through applications, data, interfaces, external networks and supporting services;
- define useful observability from business outcomes, traces, metrics and logs;
- connect alerts, incidents, runbooks, recovery, reconciliation and accountable ownership; and
- identify evidence needed before assigning impact tolerances, service objectives, Recovery Time Objectives or Recovery Point Objectives.

### Deferred work

No diagram source is created in this pass. Physical environments, products, regions, zones, deployment units, stores, service identities, network rules, supplier services, runbooks, quantitative workload evidence, impact tolerances, SLOs, RTOs and RPOs remain governed gaps. These must be added through approved physical-design and operational-governance work rather than inferred from the logical catalogue.

### Required models and artefacts

- `examples/horizon-bank/technology-resilience.md`
- `examples/horizon-bank/critical-operations.md`
- Logical application, interface, external-network and system-of-record catalogues
- Control and reconciliation catalogues
- Deployment, trust-boundary, observability, dependency and recovery views
- Operational ownership, service objectives, runbooks and exercise evidence

### Worked examples

- `HB-SCN-19 Recover Payment Service after Cyber Disruption`

## manuscript/part-05-bian-case-study/53-legacy-modernisation.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- distinguish current, transition and target architecture states;
- select a modernisation seam using business responsibility and dependency evidence;
- design data migration as reconciliation-backed state transfer;
- explain coexistence, cutover, rollback and decommissioning decisions;
- build a transition work package from governed Horizon Bank records; and
- review a migration without inventing performance or recovery targets.

### Completion checklist

- [ ] The business outcome and migration seam are explicit.
- [ ] Current, transition and target responsibilities are distinguishable.
- [ ] Every affected application, interface and external network has an owner.
- [ ] Data authority is defined before, during and after transition.
- [ ] In-flight, exceptional, dormant and historical records are covered.
- [ ] Accounting and reconciliation evidence is specified.
- [ ] Coexistence, cutover, rollback and forward-recovery paths are rehearsable.
- [ ] Temporary elements have exit conditions.
- [ ] Decommissioning covers records, consumers, access, operations and obligations.
- [ ] Remaining gaps are explicit and governed.

## manuscript/part-05-bian-case-study/54-governance-ownership-repository.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- distinguish accountability, stewardship, service ownership and control ownership;
- assign decision rights across group, legal-entity, jurisdiction and product scopes;
- operate a governed change and exception workflow;
- explain how stable identifiers, typed relationships and validation support trust;
- recognise recurring BIAN and repository governance mistakes; and
- design a practical review cadence without confusing approval with file editing.

### Completion checklist

- [ ] Every governed record has a definition, owner, status, state and scope.
- [ ] Decision rights distinguish business, data, service, control and assurance roles.
- [ ] Changes identify affected IDs and relationship impact.
- [ ] Material trade-offs have decision records.
- [ ] Exceptions have scope, compensating controls, approver and expiry conditions.
- [ ] BIAN mappings record source version, confidence and verification.
- [ ] Derived views do not compete with authoritative catalogues.
- [ ] Automated checks and human semantic review are both used.
- [ ] Superseded records remain traceable.

### Required models and artefacts

- ownership and decision-rights matrix;
- controlled vocabularies and catalogue schemas;
- change, review, exception and retirement workflow;
- relationship and coverage rules;
- architecture decision records;
- source, status and diagram registers; and
- automated validation plus human review evidence.

## manuscript/part-05-bian-case-study/55-measures-quality-gates.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- distinguish activity, coverage, quality, outcome and risk measures;
- define a measure with scope, owner, calculation and evidence;
- apply quality gates across business, data, application, integration, control and operations;
- audit the master coverage matrix against the governed catalogues;
- recognise false completeness and misleading percentages; and
- record findings so that remediation can be verified.

### Completion checklist

- [ ] Every measure states purpose, population, calculation, owner and evidence.
- [ ] Targets are approved rather than invented.
- [ ] Gate failures cannot be averaged away.
- [ ] The audit denominator comes from governed required scope.
- [ ] `Pending` is reported as a gap.
- [ ] Typed references and semantic coherence are both tested.
- [ ] Accounting, reconciliation, control and operational evidence are sampled.
- [ ] Findings have severity, affected ID, owner and verification method.
- [ ] Repairs are followed by fresh validation.

### Required models and artefacts

- controlled catalogue schemas and vocabularies;
- master coverage matrix;
- scenario catalogue;
- metric definitions and evidence register;
- quality-gate record;
- review findings and decision log; and
- automated validation results.

## manuscript/part-05-bian-case-study/56-integrated-scenarios-reference.md

### Reader outcomes

By the end of this chapter, the reader should be able to:

- define an end-to-end scenario with a bounded trigger and outcome;
- trace a scenario across all governed architecture dimensions;
- select complementary ArchiMate-informed, Business Process Model and Notation (BPMN), C4, Unified Modeling Language (UML) and data views;
- assess a Banking Industry Architecture Network (BIAN) candidate without turning it into an implementation boundary;
- use practical templates for scenario, application and transition decisions; and
- review integrated scenarios for gaps, contradictions and false precision.

### Completion checklist

- [ ] Trigger, outcome, scope and owner are explicit.
- [ ] Business domain, capability, value stream, process and product are distinguished.
- [ ] Every participating application has a named responsibility.
- [ ] Data authority is stated by purpose and lifecycle stage.
- [ ] Interfaces include type, direction and external network where relevant.
- [ ] Accounting events and reconciliations cover financial or governed state changes.
- [ ] Controls are connected to decisions and evidence.
- [ ] Critical operations, support and recovery are included.
- [ ] BIAN candidates have version, confidence and verification status.
- [ ] Current, transition and target elements are not confused.
- [ ] The coverage row records `Pending` and a gap where evidence is absent.

### Required models and artefacts

- governed scenario record;
- scope and responsibility map;
- process or collaboration view where human work matters;
- runtime interaction view where ordering matters;
- information, authority and lineage view;
- accounting and reconciliation trace where financial state changes;
- control and critical-operation trace;
- transition view where current and target states differ; and
- coverage row plus explicit gaps.

## manuscript/part-06-practical-reference/57-choose-the-right-diagram.md

### Reader outcomes

By the end of this chapter, you should be able to:

- turn a vague request for "a diagram" into an architecture question that could be contradicted;
- name the audience, decision and deadline that constrain the answer;
- pick one abstraction level and keep a diagram inside it;
- select one primary notation and defend it against nearby alternatives;
- add complementary views only where they answer something the first view cannot; and
- review a model set for gaps and unnecessary detail before drawing.

## manuscript/part-06-practical-reference/58-minimum-diagram-sets.md

### Reader outcomes

By the end of this chapter, you should be able to:

- name a defensible starting set for each of eight contexts, with notation and abstraction level;
- justify each artefact by the decision it supports, not by convention;
- state what you left out and why the omission is safe; and
- decide what to add first when the context hardens.

## manuscript/part-06-practical-reference/59-diagram-quality-guidelines.md

### Reader outcomes

By the end of this chapter, you should be able to:

- state the rule behind each common diagram complaint in a form a reviewer can check;
- separate what can be measured from what needs judgement, and record both honestly;
- apply the contrast, colour-redundancy and text-size rules that keep a figure usable in greyscale and for readers with colour vision deficiency; and
- score a figure with a rubric, turn the score into a publish, revise or split decision, and write an equivalent standard for your own repository.

## manuscript/part-06-practical-reference/60-common-modelling-mistakes.md

### Reader outcomes

By the end of this chapter, you should be able to:

- name nine recurring defects precisely enough to raise them without sounding subjective;
- express each defect as a decision that becomes wrong, not as an appearance problem;
- apply a one-minute detection test to a diagram you have never seen;
- state the smallest correction, so a review produces an edit rather than a redraw; and
- recognise when each defect is acceptable, and triage a diagram into a defect register.

## manuscript/part-06-practical-reference/61-modelling-tools-diagrams-as-code.md

### Reader outcomes

By the end of this chapter, you should be able to:

- say what each tool category does well, what it does badly, and what its output can be reused for;
- explain how a tool behaves under version control and in code review;
- write a small, correct diagram in PlantUML, Mermaid and the Structurizr Domain-Specific Language (DSL);
- distinguish a model that can be queried from a picture that must be redrawn;
- design a reproducible render, validate and publish pipeline with a gate that can fail; and
- recognise which tool facts are volatile and check them against the official source.

## manuscript/part-06-practical-reference/62-architecture-review-checklists.md

### Reader outcomes

By the end of this chapter, you should be able to:

- run a domain review from a checklist without inventing questions in the meeting;
- tell an observable item from an opinion item, and rewrite the second kind;
- give every finding a default severity and defend raising or lowering it;
- decide whether a finding blocks the decision or is tracked after it;
- work out which reviews should already have happened at a lifecycle stage; and
- apply the checklists to Horizon Bank payment work.

## manuscript/part-06-practical-reference/63-architecture-repository-practice.md

### Reader outcomes

By the end of this chapter, you should be able to:

- lay out a repository so that an artefact's location follows from its kind;
- design identifiers that survive renames, reorganisations and rewrites;
- build a traceable chain from a business outcome to the evidence behind it;
- separate the original Architecture Decision Record (ADR) pattern from later extensions;
- run status and ownership vocabularies without conflating them;
- choose which rules are worth automating, and know what each check costs; and
- retire an artefact without making the current view ambiguous.

## Flagged: not removed, needs a decision

| File | Section | Words |
|---|---|---|
| manuscript/part-02-modelling-languages/11-infrastructure-deployment-modelling.md | Source requirements | 121 |
| manuscript/part-03-diagram-selection/14-business-strategy-capabilities.md | Required models and artefacts | 62 |
| manuscript/part-03-diagram-selection/14-business-strategy-capabilities.md | Source requirements | 103 |
| manuscript/part-03-diagram-selection/15-business-processes.md | Required models and artefacts | 80 |
| manuscript/part-03-diagram-selection/16-software-structure.md | Required models and artefacts | 45 |
| manuscript/part-03-diagram-selection/17-user-system-interaction.md | Required models and artefacts | 56 |
| manuscript/part-03-diagram-selection/17-user-system-interaction.md | Source requirements | 74 |
| manuscript/part-03-diagram-selection/18-integration-runtime-behaviour.md | Required models and artefacts | 56 |
| manuscript/part-03-diagram-selection/18-integration-runtime-behaviour.md | Worked examples | 21 |
| manuscript/part-03-diagram-selection/18-integration-runtime-behaviour.md | Source requirements | 69 |
| manuscript/part-03-diagram-selection/19-data-architecture.md | Required models and artefacts | 47 |
| manuscript/part-03-diagram-selection/19-data-architecture.md | Source requirements | 82 |
| manuscript/part-03-diagram-selection/20-infrastructure-deployment.md | Required models and artefacts | 21 |
| manuscript/part-03-diagram-selection/20-infrastructure-deployment.md | Source requirements | 89 |
| manuscript/part-03-diagram-selection/21-security-architecture.md | Required models and artefacts | 24 |
| manuscript/part-03-diagram-selection/21-security-architecture.md | Source requirements | 60 |
| manuscript/part-03-diagram-selection/22-transformation-migration.md | Source requirements | 51 |
| manuscript/part-03-diagram-selection/23-decisions-business-rules.md | Source requirements | 51 |
| manuscript/part-04-architecture-lifecycle/24-discovery-problem-definition.md | Source requirements | 49 |
| manuscript/part-04-architecture-lifecycle/25-requirements-analysis.md | Required models and artefacts | 41 |
| manuscript/part-04-architecture-lifecycle/25-requirements-analysis.md | Worked examples | 25 |
| manuscript/part-04-architecture-lifecycle/25-requirements-analysis.md | Source requirements | 35 |
| manuscript/part-04-architecture-lifecycle/26-solution-design.md | Required models and artefacts | 41 |
| manuscript/part-04-architecture-lifecycle/26-solution-design.md | Worked examples | 23 |
| manuscript/part-04-architecture-lifecycle/26-solution-design.md | Source requirements | 46 |
| manuscript/part-04-architecture-lifecycle/27-detailed-design-implementation.md | Required models and artefacts | 36 |
| manuscript/part-04-architecture-lifecycle/27-detailed-design-implementation.md | Worked examples | 21 |
| manuscript/part-04-architecture-lifecycle/27-detailed-design-implementation.md | Source requirements | 28 |
| manuscript/part-04-architecture-lifecycle/28-architecture-review.md | Required models and artefacts | 43 |
| manuscript/part-04-architecture-lifecycle/28-architecture-review.md | Worked examples | 27 |
| manuscript/part-04-architecture-lifecycle/28-architecture-review.md | Source requirements | 48 |
| manuscript/part-04-architecture-lifecycle/29-operations-support.md | Required models and artefacts | 40 |
| manuscript/part-04-architecture-lifecycle/29-operations-support.md | Worked examples | 19 |
| manuscript/part-04-architecture-lifecycle/29-operations-support.md | Source requirements | 57 |
| manuscript/part-04-architecture-lifecycle/30-change-migration.md | Required models and artefacts | 70 |
| manuscript/part-04-architecture-lifecycle/30-change-migration.md | Worked examples | 26 |
| manuscript/part-04-architecture-lifecycle/30-change-migration.md | Source requirements | 36 |
| manuscript/part-05-bian-case-study/31-bian-essentials.md | Source requirements | 49 |
| manuscript/part-05-bian-case-study/32-how-a-bank-works.md | Source requirements | 29 |
| manuscript/part-05-bian-case-study/33-enterprise-business-architecture.md | Source requirements | 33 |
| manuscript/part-05-bian-case-study/34-application-integration-landscape.md | Required models and artefacts | 48 |
| manuscript/part-05-bian-case-study/34-application-integration-landscape.md | Source requirements | 64 |
| manuscript/part-05-bian-case-study/35-information-data-architecture.md | Required models and artefacts | 34 |
| manuscript/part-05-bian-case-study/35-information-data-architecture.md | Source requirements | 85 |
| manuscript/part-05-bian-case-study/36-technology-security-resilience.md | Required models and artefacts | 30 |
| manuscript/part-05-bian-case-study/36-technology-security-resilience.md | Source requirements | 75 |
| manuscript/part-05-bian-case-study/37-customer-party-onboarding.md | Required models and artefacts | 207 |
| manuscript/part-05-bian-case-study/37-customer-party-onboarding.md | Worked examples | 46 |
| manuscript/part-05-bian-case-study/37-customer-party-onboarding.md | Source requirements | 63 |
| manuscript/part-05-bian-case-study/38-deposits-accounts.md | Required models and artefacts | 132 |
| manuscript/part-05-bian-case-study/38-deposits-accounts.md | Worked examples | 171 |
| manuscript/part-05-bian-case-study/38-deposits-accounts.md | Source requirements | 43 |
| manuscript/part-05-bian-case-study/39-lending-credit.md | Required models and artefacts | 179 |
| manuscript/part-05-bian-case-study/39-lending-credit.md | Worked examples | 165 |
| manuscript/part-05-bian-case-study/39-lending-credit.md | Source requirements | 71 |
| manuscript/part-05-bian-case-study/40-collateral-limits-recovery.md | Required models and artefacts | 121 |
| manuscript/part-05-bian-case-study/40-collateral-limits-recovery.md | Worked examples | 154 |
| manuscript/part-05-bian-case-study/40-collateral-limits-recovery.md | Source requirements | 45 |
| manuscript/part-05-bian-case-study/41-payments.md | Required models and artefacts | 110 |
| manuscript/part-05-bian-case-study/41-payments.md | Source requirements | 34 |
| manuscript/part-05-bian-case-study/42-cards-acquiring.md | Required models and artefacts | 111 |
| manuscript/part-05-bian-case-study/42-cards-acquiring.md | Source requirements | 34 |
| manuscript/part-05-bian-case-study/43-corporate-cash-trade.md | Required models and artefacts | 112 |
| manuscript/part-05-bian-case-study/43-corporate-cash-trade.md | Source requirements | 37 |
| manuscript/part-05-bian-case-study/44-wealth-securities-custody.md | Required models and artefacts | 112 |
| manuscript/part-05-bian-case-study/44-wealth-securities-custody.md | Source requirements | 50 |
| manuscript/part-05-bian-case-study/45-treasury-markets-alm.md | Source requirements | 23 |
| manuscript/part-05-bian-case-study/46-finance-accounting-gl.md | Source requirements | 25 |
| manuscript/part-05-bian-case-study/47-risk-compliance-financial-crime.md | Source requirements | 24 |
| manuscript/part-05-bian-case-study/48-channels-workflow-shared-services.md | Source requirements | 27 |
| manuscript/part-05-bian-case-study/49-bian-mapping-method.md | Source requirements | 41 |
| manuscript/part-05-bian-case-study/50-application-service-team-boundaries.md | Source requirements | 42 |
| manuscript/part-05-bian-case-study/51-apis-events-batch-files.md | Source requirements | 41 |
| manuscript/part-05-bian-case-study/52-deployment-security-resilience-ops.md | Source requirements | 45 |
| manuscript/part-05-bian-case-study/53-legacy-modernisation.md | Required models and artefacts | 95 |
| manuscript/part-05-bian-case-study/53-legacy-modernisation.md | Worked examples | 50 |
| manuscript/part-05-bian-case-study/53-legacy-modernisation.md | Source requirements | 50 |
| manuscript/part-05-bian-case-study/54-governance-ownership-repository.md | Worked examples | 45 |
| manuscript/part-05-bian-case-study/54-governance-ownership-repository.md | Source requirements | 48 |
| manuscript/part-05-bian-case-study/55-measures-quality-gates.md | Worked examples | 42 |
| manuscript/part-05-bian-case-study/55-measures-quality-gates.md | Source requirements | 74 |
| manuscript/part-05-bian-case-study/56-integrated-scenarios-reference.md | Worked examples | 58 |
| manuscript/part-05-bian-case-study/56-integrated-scenarios-reference.md | Source requirements | 57 |
| manuscript/part-06-practical-reference/57-choose-the-right-diagram.md | Required models and artefacts | 62 |
| manuscript/part-06-practical-reference/57-choose-the-right-diagram.md | Worked examples | 35 |
| manuscript/part-06-practical-reference/57-choose-the-right-diagram.md | Source requirements | 58 |
| manuscript/part-06-practical-reference/58-minimum-diagram-sets.md | Required models and artefacts | 237 |
| manuscript/part-06-practical-reference/58-minimum-diagram-sets.md | Worked examples | 23 |
| manuscript/part-06-practical-reference/58-minimum-diagram-sets.md | Source requirements | 71 |
| manuscript/part-06-practical-reference/59-diagram-quality-guidelines.md | Required models and artefacts | 41 |
| manuscript/part-06-practical-reference/59-diagram-quality-guidelines.md | Worked examples | 54 |
| manuscript/part-06-practical-reference/59-diagram-quality-guidelines.md | Source requirements | 66 |
| manuscript/part-06-practical-reference/60-common-modelling-mistakes.md | Required models and artefacts | 28 |
| manuscript/part-06-practical-reference/60-common-modelling-mistakes.md | Worked examples | 40 |
| manuscript/part-06-practical-reference/60-common-modelling-mistakes.md | Source requirements | 50 |
| manuscript/part-06-practical-reference/61-modelling-tools-diagrams-as-code.md | Required models and artefacts | 47 |
| manuscript/part-06-practical-reference/61-modelling-tools-diagrams-as-code.md | Worked examples | 33 |
| manuscript/part-06-practical-reference/61-modelling-tools-diagrams-as-code.md | Source requirements | 82 |
| manuscript/part-06-practical-reference/62-architecture-review-checklists.md | Required models and artefacts | 450 |
| manuscript/part-06-practical-reference/62-architecture-review-checklists.md | Worked examples | 34 |
| manuscript/part-06-practical-reference/62-architecture-review-checklists.md | Source requirements | 95 |
| manuscript/part-06-practical-reference/63-architecture-repository-practice.md | Required models and artefacts | 38 |
| manuscript/part-06-practical-reference/63-architecture-repository-practice.md | Worked examples | 28 |
| manuscript/part-06-practical-reference/63-architecture-repository-practice.md | Source requirements | 37 |


## Prerequisites sections removed by Pass A stage 2

### manuscript/part-01-fundamentals/01-what-is-architecture-modelling.md :: Prerequisites and dependencies

- No specialist prerequisite. Read Part I first when new to architecture modelling.

### manuscript/part-01-fundamentals/02-model-view-viewpoint.md :: Prerequisites and dependencies

You need only Chapter 1, and only its central idea: a model is a deliberate simplification kept for a purpose. Everything else here is built from scratch. If the words view, viewpoint and model already feel interchangeable to you, that is the confusion this chapter exists to clear up.

### manuscript/part-01-fundamentals/03-reading-architecture-diagrams.md :: Prerequisites and dependencies

Chapter 2 is the only thing you need, and mainly for one distinction: a view answers a question for somebody. This chapter is about the reader's side of that bargain, so bring a diagram you have been handed and never fully understood.

### manuscript/part-02-modelling-languages/04-uml.md :: Prerequisites and dependencies

Chapters 2 and 3 give you the vocabulary of views and the habit of reading a diagram before judging it, and both pay off here. You do not need any prior UML. If you have met UML before and disliked it, start at the section on which diagram families are actually worth your time, because the usual complaint is about the ones this book leaves out.

### manuscript/part-02-modelling-languages/05-c4-model.md :: Prerequisites and dependencies

Read Chapter 2 for the idea of an abstraction level, which C4 turns into its whole structure. You do not need Chapter 4 first: C4 is not a UML profile and does not depend on it. Reading them together is useful mainly for the contrast, because the two answer different questions.

### manuscript/part-02-modelling-languages/06-bpmn.md :: Prerequisites and dependencies

Chapter 2 supplies view and viewpoint, and Chapter 3 supplies the reading habit. No prior process-modelling experience is assumed. If you have drawn flowcharts, you already have most of the intuition; what BPMN adds is precision about who performs each step and what happens when one fails.

### manuscript/part-02-modelling-languages/07-archimate.md :: Prerequisites and dependencies

Chapter 2 matters here, because ArchiMate is organised by layer and you need the idea of an abstraction level to see why. Chapter 4 and Chapter 5 are useful contrast rather than prerequisite. ArchiMate answers a question neither of them does, which is how business, application and technology concerns connect.

### manuscript/part-02-modelling-languages/08-data-modelling.md :: Prerequisites and dependencies

Chapter 2 is enough preparation. Data modelling is where many readers arrive with existing habits from database design, so the more useful preparation is a willingness to separate the conceptual question, what things exist and how do they relate, from the physical one, how is that stored.

### manuscript/part-02-modelling-languages/09-decision-modelling.md :: Prerequisites and dependencies

Chapter 6 helps, because a decision usually sits inside a process and this chapter explains why pulling it out is worth the effort. That is a helpful sequence rather than a hard requirement. If decisions in your organisation currently live in code comments and email threads, you can start here.

### manuscript/part-02-modelling-languages/10-domain-event-modelling.md :: Prerequisites and dependencies

Chapter 8 is worth reading first, because domain and event modelling both concern themselves with meaning rather than storage, and the contrast makes each clearer. Beyond that, the only real prerequisite is a domain you know well enough to argue about.

### manuscript/part-02-modelling-languages/11-infrastructure-deployment-modelling.md :: Prerequisites and dependencies

- Chapter 4: UML
- Chapter 5: C4 Model
- Chapter 10: Domain and Event Modelling
- Chapter 3: How to Read Architecture Diagrams is useful background for diagram review, but not required.

### manuscript/part-02-modelling-languages/12-security-modelling.md :: Prerequisites and dependencies

Chapter 2 supplies the vocabulary. Chapter 11 is useful but not required, since security concerns cut across every layer rather than sitting on top of infrastructure. What this chapter does assume is that you are willing to model what an attacker can do, not only what a user is supposed to do.

### manuscript/part-02-modelling-languages/13-other-modelling-approaches.md :: Prerequisites and dependencies

Read Chapters 2 and 3 first. Beyond that, this chapter is deliberately samplable: each approach stands on its own, and you can jump to the one you need. C4, ArchiMate, domain and event modelling and security modelling each get a fuller treatment elsewhere in Part II, and this chapter points to those rather than repeating them.

### manuscript/part-03-diagram-selection/14-business-strategy-capabilities.md :: Prerequisites and dependencies

Chapter 2 supplies view and viewpoint, and Chapter 13 introduces capability and value-stream thinking in outline. If you have never had to explain to an executive why a capability is not a department or a system, start with Chapter 13. ArchiMate in Chapter 7 gives one formal way to express these ideas, but it is an option here rather than a requirement.

### manuscript/part-03-diagram-selection/15-business-processes.md :: Prerequisites and dependencies

Chapter 6 teaches the notation this chapter selects between, so read it first if BPMN is new to you. Chapter 9 helps when the process you are modelling turns on a decision. This chapter is about choosing, not about syntax, so a working familiarity is enough.

### manuscript/part-03-diagram-selection/16-software-structure.md :: Prerequisites and dependencies

Chapter 5 is the one that matters, because C4 provides most of the vocabulary used here. Chapter 4 is useful when you need the finer-grained UML views this chapter recommends sparingly. You do not need both before starting.

### manuscript/part-03-diagram-selection/17-user-system-interaction.md :: Prerequisites and dependencies

Chapter 4 supplies the sequence and use case diagrams this chapter selects between. Chapter 6 is worth having if the interaction you are modelling crosses an organisational boundary, because the choice between a process view and an interaction view is often the real question.

### manuscript/part-03-diagram-selection/18-integration-runtime-behaviour.md :: Prerequisites and dependencies

Chapter 4 supplies sequence diagrams and Chapter 10 supplies the event vocabulary, and both earn their place here. Chapter 5 helps if you are working at container level. Integration is the subject where mixing abstraction levels does the most damage, so Chapter 2 is worth a second look.

### manuscript/part-03-diagram-selection/19-data-architecture.md :: Prerequisites and dependencies

Chapter 8 is the real prerequisite, since this chapter selects between the data views it teaches. Chapter 10 helps when ownership of meaning is contested, and Chapter 18 helps when data moves between systems rather than sitting still. Take the first, and the others as you need them.

### manuscript/part-03-diagram-selection/20-infrastructure-deployment.md :: Prerequisites and dependencies

- Chapter 11: Infrastructure and Deployment Modelling
- Chapter 19: Modelling Data Architecture
- Chapter 21: Modelling Security Architecture follows this chapter and adds trust,
  threat and control concerns.

### manuscript/part-03-diagram-selection/21-security-architecture.md :: Prerequisites and dependencies

- Chapter 12: Security Modelling introduces the techniques used here.
- Chapter 20: Modelling Infrastructure and Deployment separates placement and network
  concerns from security analysis.
- Chapter 22: Modelling Transformation and Migration follows this chapter and addresses
  change between architecture states.

### manuscript/part-03-diagram-selection/22-transformation-migration.md :: Prerequisites and dependencies

- Chapter 7: ArchiMate introduces implementation and migration concepts.
- Chapter 13: Other Useful Modelling Approaches introduces roadmaps, landscapes and heat maps.
- Chapter 21: Modelling Security Architecture precedes this chapter.
- Chapter 23: Modelling Decisions and Business Rules follows this chapter.
- Chapter 30: Change and Migration will apply these views during the architecture lifecycle.

### manuscript/part-03-diagram-selection/23-decisions-business-rules.md :: Prerequisites and dependencies

- Chapter 9 introduces Decision Model and Notation (DMN), decision tables, decision trees, DRDs and the relationship between BPMN and DMN.
- Chapter 15 explains process-model selection.
- Chapter 22 explains transformation and migration views.
- Chapter 24 follows with discovery and problem definition.

### manuscript/part-04-architecture-lifecycle/24-discovery-problem-definition.md :: Prerequisites and dependencies

- Chapter 2 explains stakeholders, concerns, views and viewpoints.
- Chapters 14 to 23 explain how to select models for particular architecture needs.
- Chapter 23 separates policy, business rules and decisions.
- Chapter 25 follows with requirements and analysis.

Discovery can revisit earlier work at any point. These chapters describe a useful lifecycle, not one mandatory linear method.

### manuscript/part-04-architecture-lifecycle/25-requirements-analysis.md :: Prerequisites and dependencies

Read Chapter 24 first. Chapters 4, 6, 8, 10, 13 and 17 provide deeper guidance on Unified Modeling Language (UML), Business Process Model and Notation (BPMN), data, domain, requirements and interaction models. Chapter 26 uses the outputs created here.

### manuscript/part-04-architecture-lifecycle/26-solution-design.md :: Prerequisites and dependencies

Read Chapter 25 first. Chapters 5, 8, 10, 11, 12, 16, 18, 19, 20, 21 and 23 provide deeper guidance on C4, data, domain, deployment, security, software structure, runtime behaviour and decisions. Chapter 27 takes the architectural intent established here into implementable detail.

### manuscript/part-04-architecture-lifecycle/27-detailed-design-implementation.md :: Prerequisites and dependencies

Read Chapter 26 first. Chapters 4, 8, 10, 11, 12, 18, 19, 20, 21 and 23 provide deeper guidance on structure, data, events, deployment, security and decisions. Chapter 28 explains architecture review.

### manuscript/part-04-architecture-lifecycle/28-architecture-review.md :: Prerequisites and dependencies

Read Chapter 27 first. Chapters 12, 18, 19, 20 and 21 provide deeper security, integration, data, deployment and security-review techniques. Chapter 29 continues into operations and support.

### manuscript/part-04-architecture-lifecycle/29-operations-support.md :: Prerequisites and dependencies

Read Chapter 28 first. Chapters 11, 12, 18, 19 and 20 provide deeper deployment, security, runtime, data and infrastructure techniques. Chapter 30 uses operational evidence when planning change and migration.

### manuscript/part-04-architecture-lifecycle/30-change-migration.md :: Prerequisites and dependencies

Chapter 22 explains how to choose transformation and migration views. This chapter uses those views to govern real change. Chapters 24 to 29 provide the evidence thread from discovery, requirements and design through implementation, review and operations. Change may revisit any of those activities. It is not necessarily the final step in a waterfall.

### manuscript/part-05-bian-case-study/31-bian-essentials.md :: Prerequisites and dependencies

- Chapter 30: Change and Migration
- Chapters 4 to 10 for the modelling languages used in the case study

### manuscript/part-05-bian-case-study/32-how-a-bank-works.md :: Prerequisites and dependencies

This chapter assumes no banking background at all, which is the point of putting it here. Chapter 31 explains why the case study exists and how to read it. If you already work in a bank, treat this chapter as a shared vocabulary rather than as instruction, because later chapters lean on the specific words it fixes.

### manuscript/part-05-bian-case-study/33-enterprise-business-architecture.md :: Prerequisites and dependencies

Chapter 32 supplies the banking vocabulary this chapter arranges into an architecture, so read it first if the terms are new. Chapter 14 supplies capability and value-stream modelling. The Horizon Bank catalogues under `examples/horizon-bank/` are the reference throughout, and it is worth opening them alongside this chapter.

### manuscript/part-05-bian-case-study/34-application-integration-landscape.md :: Prerequisites and dependencies

- Chapter 33: Enterprise Business Architecture of Horizon Bank
- The governed Horizon Bank application, interface and external-network catalogues

### manuscript/part-05-bian-case-study/35-information-data-architecture.md :: Prerequisites and dependencies

- Chapter 34: Full Bank Application and Integration Landscape
- The governed Horizon Bank data-domain, system-of-record, accounting-event and reconciliation catalogues

### manuscript/part-05-bian-case-study/36-technology-security-resilience.md :: Prerequisites and dependencies

- Chapter 35: Enterprise Information and Data Architecture
- The governed Horizon Bank technology, application, interface, external-network, control and critical-operation catalogues

### manuscript/part-05-bian-case-study/37-customer-party-onboarding.md :: Prerequisites and dependencies

This is the first domain chapter, so it leans on the enterprise baseline more than any that follow. Chapters 33 to 36 build that baseline: the business architecture, the application landscape, the information and data architecture, and the technology and control architecture. You do not need all four in detail. What you do need is the habit of reading a responsibility from the catalogues under `examples/horizon-bank/` rather than assuming it.

### manuscript/part-05-bian-case-study/38-deposits-accounts.md :: Prerequisites and dependencies

Chapter 37 establishes the party and customer foundation that every account sits on, so read it first. The enterprise baseline in Chapters 33 to 36 supplies the landscape, and the Horizon Bank catalogues supply the identifiers. Deposits are where accounting consequences first become unavoidable, so Chapter 35 on information and authority repays a second look.

### manuscript/part-05-bian-case-study/39-lending-credit.md :: Prerequisites and dependencies

Chapter 37 supplies the customer and party foundation, and Chapter 38 supplies the account and servicing pattern that lending reuses. The enterprise baseline in Chapters 33 to 36 remains the reference. Credit is the first domain where a decision, rather than a transaction, is the thing being modelled, so Chapter 9 on decision modelling is worth revisiting.

### manuscript/part-05-bian-case-study/40-collateral-limits-recovery.md :: Prerequisites and dependencies

Chapter 39 is the direct prerequisite, because collateral, limits and exposure only make sense once origination has been modelled. The enterprise baseline in Chapters 33 to 36 supplies the landscape. This chapter also depends more heavily than most on accounting consequence, which Chapter 35 sets up.

### manuscript/part-05-bian-case-study/41-payments.md :: Prerequisites and dependencies

- Chapter 34, for the full-bank application and integration landscape.
- Chapter 35, for data authority and lineage.
- Chapter 36, for critical operations and resilience.
- Chapter 40, for limits and exposure concepts used at payment and correspondent boundaries.

### manuscript/part-05-bian-case-study/42-cards-acquiring.md :: Prerequisites and dependencies

- Chapter 37, for party onboarding and customer due diligence.
- Chapter 38, for deposit accounts used by debit cards and merchant settlement.
- Chapter 41, for payment clearing and settlement concepts.

### manuscript/part-05-bian-case-study/43-corporate-cash-trade.md :: Prerequisites and dependencies

- Chapter 37, for party, beneficial-owner and customer due-diligence concerns.
- Chapter 38, for account and deposit servicing.
- Chapters 39 and 40, for corporate credit, limits, collateral and exposure.
- Chapter 41, for payment execution and foreign exchange.

### manuscript/part-05-bian-case-study/44-wealth-securities-custody.md :: Prerequisites and dependencies

- Chapter 37, for party, relationship and customer due diligence.
- Chapter 41, for cash settlement, foreign exchange and external networks.
- Chapter 43, for complex mandates and external document flows.
- Chapter 45, for treasury market data and liquidity dependencies.

### manuscript/part-05-bian-case-study/45-treasury-markets-alm.md :: Prerequisites and dependencies

Treasury sits between the domains, so this chapter assumes you have met the payments and settlement material in Chapter 41 and the accounting material in Chapter 46, at least in outline. Chapter 36 supplies the technology and control baseline. If you read only one of those first, make it Chapter 46, because the accounting consequence is what makes treasury modelling concrete.

### manuscript/part-05-bian-case-study/46-finance-accounting-gl.md :: Prerequisites and dependencies

- Chapter 35: Horizon Bank Information and Data Architecture
- Chapter 45: Treasury, Markets, Funding, Liquidity, ALM and Capital
- Familiarity with events, interfaces and systems of record

### manuscript/part-05-bian-case-study/47-risk-compliance-financial-crime.md :: Prerequisites and dependencies

Risk and financial crime cut across every domain, so this chapter is best read after at least two of Chapters 37 to 46, whichever match your work. Chapter 36 supplies the control architecture and Chapter 12 supplies the security modelling vocabulary. The three-lines material assumes no prior audit background.

### manuscript/part-05-bian-case-study/48-channels-workflow-shared-services.md :: Prerequisites and dependencies

Channels and shared services touch every domain, so read this after any two of the domain chapters rather than before them. Chapter 34 supplies the application landscape and Chapter 37 supplies the party foundation. The recurring theme, that a shared capability must not quietly acquire domain authority, is easier to see once you have watched a domain claim it.

### manuscript/part-05-bian-case-study/49-bian-mapping-method.md :: Prerequisites and dependencies

- Chapter 31: BIAN Essentials and the Case-Study Method
- Chapter 33: Enterprise Business Architecture of Horizon Bank
- Chapters 34 to 36: application, information, technology and operating foundations
- Chapters 37 to 48: governed banking-domain responsibilities

### manuscript/part-05-bian-case-study/50-application-service-team-boundaries.md :: Prerequisites and dependencies

Chapter 49 establishes how a candidate BIAN mapping is evidenced, and this chapter depends on that discipline rather than on its conclusions. Chapter 16 supplies the software-structure vocabulary. The distinction this chapter turns on, between a logical application, a deployable service and a team, is introduced in Chapter 34 and is worth revisiting.

### manuscript/part-05-bian-case-study/51-apis-events-batch-files.md :: Prerequisites and dependencies

Chapter 50 establishes where a responsibility boundary should fall, and this chapter is about the contracts that cross it, so read them in that order. Chapter 18 supplies the integration vocabulary and Chapter 34 supplies the interface catalogue. If you are choosing between an interaction style and a delivery mechanism, the distinction is made in Chapter 18.

### manuscript/part-05-bian-case-study/52-deployment-security-resilience-ops.md :: Prerequisites and dependencies

This chapter is where logical design meets a running estate, so it draws on more of the book than most. Chapter 50 supplies the boundary reasoning and Chapter 51 the contracts. Chapters 11 and 12 supply deployment and security modelling, and Chapter 29 supplies the operational view. Read Chapter 50 first if you read only one, because deployment questions are unanswerable until responsibility is settled.

### manuscript/part-05-bian-case-study/53-legacy-modernisation.md :: Prerequisites and dependencies

- Chapter 49, for traceability and BIAN mapping;
- Chapter 50, for application, software-service and team boundaries;
- Chapter 51, for interaction styles and external networks; and
- Chapter 52, for deployment, security, resilience and operational ownership.

### manuscript/part-05-bian-case-study/54-governance-ownership-repository.md :: Prerequisites and dependencies

- Chapter 49, for full-stack traceability and mapping confidence;
- Chapter 50, for implementation-boundary decisions;
- Chapter 52, for operational ownership; and
- Chapter 53, for transition and migration governance.

### manuscript/part-05-bian-case-study/55-measures-quality-gates.md :: Prerequisites and dependencies

- Chapter 49, for traceability rules;
- Chapters 50 to 52, for implementation and operational evidence;
- Chapter 53, for transition evidence; and
- Chapter 54, for decision rights and repository governance.

### manuscript/part-05-bian-case-study/56-integrated-scenarios-reference.md :: Prerequisites and dependencies

This chapter draws on the whole of Part V, especially Chapters 37 to 48 for banking domains, Chapter 49 for BIAN traceability, Chapters 50 to 52 for implementation and operations, and Chapters 53 to 55 for migration, governance and quality audit.

### manuscript/part-06-practical-reference/57-choose-the-right-diagram.md :: Prerequisites and dependencies

Chapter 2, *Model, View and Viewpoint*, supplies the vocabulary used here. Part II describes each notation, and Part III works through subject areas such as processes, software structure, data, security and decisions. This chapter compresses those into a selection method rather than repeating notation detail. Chapter 58, *Minimum Diagram Sets*, applies the method to whole project types; Chapters 59 and 60 deal with how well a diagram is drawn, a separate question.

### manuscript/part-06-practical-reference/58-minimum-diagram-sets.md :: Prerequisites and dependencies

Chapter 57 establishes the question-first method compressed here into defaults. Part II supplies the notations used: the Unified Modeling Language (UML), Business Process Model and Notation (BPMN), Decision Model and Notation (DMN), ArchiMate and the C4 model. Chapter 23, *Modelling Decisions and Business Rules*, covers decision tables and Architecture Decision Records (ADRs), and Chapter 30, *Change and Migration*, supplies the transition and cutover discipline.

The vocabulary of view, viewpoint, model kind and correspondence comes from ISO/IEC/IEEE 42010. A minimum set is an opinionated selection, not a claim about what that standard requires.

### manuscript/part-06-practical-reference/59-diagram-quality-guidelines.md :: Prerequisites and dependencies

Chapter 57, *How to Choose the Right Diagram*, and Chapter 58, *Minimum Diagram Sets*, decide which figures should exist. This chapter asks whether each figure is good enough to publish. Chapter 61, *Modelling Tools and Diagrams as Code*, supplies the toolchain that automates several checks below.

### manuscript/part-06-practical-reference/60-common-modelling-mistakes.md :: Prerequisites and dependencies

Chapter 57, *How to Choose the Right Diagram*, and Chapter 58, *Minimum Diagram Sets*, cover which diagram to draw at all. Chapter 59, *Diagram Quality Guidelines*, sets the positive standard for one diagram; this chapter is its diagnostic companion. Chapter 61, *Modelling Tools and Diagrams as Code*, treats the last defect here, Chapter 62, *Architecture Review Checklists*, embeds these checks in governed review, and Chapter 63, *Building and Maintaining an Architecture Repository*, addresses the ownership problem behind stale diagrams.

### manuscript/part-06-practical-reference/61-modelling-tools-diagrams-as-code.md :: Prerequisites and dependencies

Chapter 57 explains how to choose a diagram type and chapter 58 defines minimum diagram sets; this chapter assumes that choice is made. Chapter 59 sets the quality bar these checks partly enforce and chapter 60 lists the mistakes no tool prevents. Chapter 62 supplies review checklists and chapter 63 covers the wider architecture repository. Parts II and III teach the notations, so Unified Modeling Language (UML), Business Process Model and Notation (BPMN), ArchiMate, C4 and Decision Model and Notation (DMN) syntax is not repeated here.

### manuscript/part-06-practical-reference/63-architecture-repository-practice.md :: Prerequisites and dependencies

Chapter 61, *Modelling Tools and Diagrams as Code*, covers the tooling that produces artefacts, and Chapter 62, *Architecture Review Checklists*, covers judging one artefact. This chapter keeps a whole body of work trustworthy over years, drawing on Chapter 23, *Modelling Decisions and Business Rules*, and Chapter 30, *Change and Migration*.


## Apparatus removed by Pass A stage 3

## manuscript/part-02-modelling-languages/11-infrastructure-deployment-modelling.md

### Source requirements

- `[OMG-UML]` is the primary source for UML deployment-diagram terminology.
- `[C4-OFFICIAL]` is the source for C4 deployment-diagram framing.
- `[NIST-SP-800-145]` supports cloud computing and cloud deployment-model terminology.
- `[KUBERNETES-DOCS-2026]` supports Kubernetes terminology for Pods, Deployments, ReplicaSets, StatefulSets, Services, Nodes, Namespaces, Gateway API and Ingress.
- `[AWS-WA-RELIABILITY-2026]` supports cloud reliability concerns used as practical guidance, without making the chapter AWS-specific.
- `[NIST-SP-800-34R1]` is historical official NIST guidance used informatively for Recovery Time Objective (RTO), Recovery Point Objective (RPO) and contingency-planning terminology. It is not presented here as a current banking regulation or as an unqualified current normative source.
- `[OPENTELEMETRY-DOCS-2026]` supports observability terminology for traces, metrics, logs, instrumentation, collection and export.
- `[INFRA-DIAGRAM-TOOL-GUIDANCE-2026]` supports practical infrastructure diagram tool and icon-library guidance.

## manuscript/part-03-diagram-selection/14-business-strategy-capabilities.md

### Required models and artefacts

The reader meets two figures specified for this chapter, plus figures reused from earlier chapters:

- FIG-14-01: Horizon Bank Strategy-to-Capability Traceability View, an ArchiMate-informed teaching view of the driver-to-work-package thread.
- FIG-14-02: Horizon Bank Onboarding Value Stream to Capability Cross-Map, a capability-by-stage matrix.
- Reused for reference: FIG-07-01 capability map, FIG-07-05 motivation view, FIG-13-02 onboarding value stream and FIG-13-05 capability heat map.

### Source requirements

- `[OPEN-GROUP-ARCHIMATE-4]` supports the motivation and strategy concept names used here (driver, goal, outcome, capability, course of action and work package) and the removal of the former `Constraint` element. It does not support formal relationship semantics in this book, because the licensed specification text is out of scope for this AI-assisted drafting; see the research note.
- `[OPEN-GROUP-BIZARCH-GUIDES-2022]` supports capability maps and value streams as business architecture elements used for planning.
- `[AUTHOR-HEAT-MAP-CONVENTIONS-2026]` records the local heat-map scoring and legend convention reused here.
- `[ISO-42010]` supports the stakeholder and concern vocabulary from Chapter 2.
- Controlled names come from `examples/horizon-bank/capabilities.md`, `examples/horizon-bank/actors.md` and `examples/simple-online-store/README.md`.

## manuscript/part-03-diagram-selection/15-business-processes.md

### Required models and artefacts

This chapter uses a mixed notation selection guide as manuscript tables and one original decision-guide figure. It also reuses existing figures from earlier chapters:

- FIG-15-01: Choosing the Right Business Process Model.
- FIG-06-01: Online Store order fulfilment BPMN process.
- FIG-06-02: Horizon Bank customer onboarding BPMN collaboration.
- FIG-06-03: Horizon Bank payment repair BPMN exception collaboration.
- FIG-04-05: Horizon Bank payment validation activity diagram.
- FIG-09-04: BPMN and DMN Responsibility Split.
- FIG-13-02: Horizon Bank Customer Onboarding Value Stream.

## manuscript/part-03-diagram-selection/16-software-structure.md

### Required models and artefacts

This chapter uses one original selection-guide figure and one manuscript selection table:

- FIG-16-01: Choosing the Right Software Structure View.
- Software-structure view selection table.

The chapter also refers to earlier C4 and Unified Modeling Language (UML) material, but it does not re-teach those notations.

## manuscript/part-03-diagram-selection/17-user-system-interaction.md

### Required models and artefacts

This chapter uses one original selection-guide figure and one manuscript selection
table:

- FIG-17-01: Choosing the Right User and System Interaction View.
- User and system interaction view selection table.

The chapter also refers to earlier Unified Modeling Language (UML), C4 and Business
Process Model and Notation (BPMN) material, but it does not re-teach those notations.

### Source requirements

- `[OMG-UML]` supports UML use case, sequence, activity and state machine terminology
  reused from Chapter 4.
- `[C4-OFFICIAL]` supports the C4 dynamic view framing reused from Chapter 5.
- `[OMG-BPMN]` supports BPMN collaboration terminology reused from Chapter 6.
- User journey, service blueprint, wireframe, screen flow and API interaction guidance
  is the author's practical interpretation for beginner architecture work.
- Existing source notes are sufficient for this chapter; no new source note is required.

## manuscript/part-03-diagram-selection/18-integration-runtime-behaviour.md

### Required models and artefacts

This chapter uses one original selection-guide specification and one manuscript
selection table:

- FIG-18-01: Choosing the Right Integration and Runtime Behaviour View.
- Integration and runtime behaviour view selection table.

`FIG-18-01` is specified and registered, but source and SVG export are deferred until
the author approves the diagram specification, as required by the repository diagram
workflow.

### Worked examples

- Simple Online Store checkout, payment and delivery integration.
- Horizon Bank payment submission, screening, posting, status update and event
  publication.

### Source requirements

- `[OMG-UML]` supports UML sequence diagram terminology reused from Chapter 4.
- `[C4-OFFICIAL]` supports C4 dynamic diagram terminology reused from Chapter 5.
- `[OMG-BPMN]` supports BPMN message-flow terminology where business-process
  collaboration is discussed.
- `[CNCF-CLOUDEVENTS-1.0.2]` supports CloudEvents envelope terminology reused from
  Chapter 10.
- `[ASYNCAPI-3.1.0]` supports message-driven API contract terminology reused from
  Chapter 10.
- Existing source notes are sufficient for this chapter; no new source note is required.

## manuscript/part-03-diagram-selection/19-data-architecture.md

### Required models and artefacts

This chapter uses one original selection-guide specification and one manuscript
selection table:

- FIG-19-01: Choosing the Right Data Architecture View.
- Data architecture view selection table.

`FIG-19-01` is specified, rendered as Scalable Vector Graphics (SVG), visually reviewed
and registered at `Review`. The figure is not marked `Approved`.

### Source requirements

- `[CHEN-ER-1976]` supports the entity, relationship and attribute foundation.
- `[CODD-RELATIONAL-1970]` supports separation of logical structure from physical
  storage concerns.
- `[DEMARCO-STRUCTURED-ANALYSIS-1979]` supports the established use of DFDs to show
  data movement and transformation.
- `[W3C-PROV-DM-2013]` supports provenance concepts used in lineage guidance.
- `[DAMA-DMBOK2-2017]` provides practitioner context for data architecture, ownership,
  metadata, quality and lifecycle concerns.

Existing source notes are sufficient. This chapter applies the techniques introduced in
Chapter 8 and does not introduce a new normative notation or version-sensitive claim.

## manuscript/part-03-diagram-selection/20-infrastructure-deployment.md

### Required models and artefacts

- `FIG-20-01`: Choosing the Right Infrastructure and Deployment View, specification,
  PlantUML source and Scalable Vector Graphics (SVG) export completed and reviewed.

### Source requirements

- The Object Management Group (OMG) source `[OMG-UML]` supports Unified Modeling
  Language (UML) deployment terminology.
- `[C4-OFFICIAL]` supports C4 deployment-diagram framing.
- National Institute of Standards and Technology (NIST) Special Publication 800-145,
  recorded as `[NIST-SP-800-145]`, supports cloud service and deployment-model
  terminology.
- `[KUBERNETES-DOCS-2026]` supports Kubernetes object terminology.
- Amazon Web Services (AWS) guidance, recorded as `[AWS-WA-RELIABILITY-2026]`, supports
  cloud reliability concerns and is used as vendor-specific guidance rather than a
  universal standard.
- `[NIST-SP-800-34R1]` is historical official guidance used informatively for recovery
  terminology and planning.
- `[OPENTELEMETRY-DOCS-2026]` supports observability terminology.

## manuscript/part-03-diagram-selection/21-security-architecture.md

### Required models and artefacts

- `FIG-21-01`: Choosing the Right Security Architecture View, specification, PlantUML
  source, Scalable Vector Graphics (SVG) export and Portable Network Graphics (PNG)
  review preview completed.

### Source requirements

The chapter reuses the registered security sources from Chapter 12. National Institute
of Standards and Technology (NIST) guidance supports risk, zero-trust, control and
privacy framing. Open Worldwide Application Security Project (OWASP) guidance supports
threat modelling and verifiable application-security concerns. Microsoft documentation
supports the STRIDE threat categories. These sources inform selection and review; they
do not prescribe one mandatory diagram set.

## manuscript/part-03-diagram-selection/22-transformation-migration.md

### Source requirements

The chapter reuses the registered ArchiMate 4 source for formal implementation and migration concepts. The focused source note under `research/transformation/` records the practical interpretation used here. Roadmaps, dependency maps, wave plans, cutover views and benefit maps are presented as architecture viewpoints or local planning conventions unless a named notation is stated.

## manuscript/part-03-diagram-selection/23-decisions-business-rules.md

### Source requirements

This chapter uses the Object Management Group (OMG) DMN 1.5 and BPMN 2.0.2 specifications for formal terminology. It uses Michael Nygard's original ADR article for the lightweight record pattern. Decision trees and trade-off matrices are presented as general techniques, not OMG notations. Detailed source notes are under `research/dmn/`, `research/bpmn/` and `research/other-modelling/`.

## manuscript/part-04-architecture-lifecycle/24-discovery-problem-definition.md

### Source requirements

This chapter uses ISO/IEC/IEEE 42010:2022 for architecture-description concepts, official C4 guidance for system context, The Open Group business-capability guidance, and Object Management Group (OMG) Business Process Model and Notation (BPMN) 2.0.2 for process terminology. The recommended discovery pack and gate are author guidance, not requirements imposed by those sources.

## manuscript/part-04-architecture-lifecycle/25-requirements-analysis.md

### Required models and artefacts

A useful analysis baseline normally includes a system context, prioritised requirement catalogue, selected scenarios or use cases, process view, conceptual information or domain model, quality attribute scenarios, constraints and assumptions log, and traceability view. The set should remain proportionate to risk.

### Worked examples

The Online Store checkout provides the detailed thread in this chapter. Horizon Bank cross-border payments show how the same reasoning scales to regulated, multi-party change.

### Source requirements

Formal claims use current primary material from ISO, the Object Management Group (OMG), the Software Engineering Institute and the National Institute of Standards and Technology (NIST). Practical model-set and stage-gate guidance is the author's recommendation.

## manuscript/part-04-architecture-lifecycle/26-solution-design.md

### Required models and artefacts

A useful solution design baseline normally includes the design drivers, evaluated options, selected boundaries and responsibilities, important interactions, logical information ownership, security and trust considerations, deployment intent, ADRs, risks and traceability. The set is tailored to the decision and its risk.

### Worked examples

The Online Store checkout continues the trace from Chapter 25. Horizon Bank cross-border payments show how the reasoning scales to regulated, multi-party change.

### Source requirements

Formal notation claims rely on the official C4 guidance and Object Management Group (OMG) Unified Modeling Language (UML) specification. Quality attribute reasoning uses primary Software Engineering Institute guidance. ADR guidance uses Michael Nygard's original article. The model-set, option-assessment and gate guidance are the author's practical recommendations.

## manuscript/part-04-architecture-lifecycle/27-detailed-design-implementation.md

### Required models and artefacts

A proportionate set may include component responsibilities, interface contracts, event schemas, a physical data model, control specifications, deployment and configuration definitions, observability design, test cases, ADRs and trace links. It is not a mandatory document pack.

### Worked examples

Online Store checkout continues the trace from Chapters 25 and 26. Horizon Bank cross-border payment illustrates stronger control and evidence needs.

### Source requirements

Contract terminology uses official OpenAPI and AsyncAPI specifications. Deployment and observability statements use official Kubernetes and OpenTelemetry documentation. The stage gate and repository practice are the author's recommendations.

## manuscript/part-04-architecture-lifecycle/28-architecture-review.md

### Required models and artefacts

A proportionate review package may contain a scope statement, stakeholder concerns, selected architecture views, requirements and Architecture Decision Records (ADRs), risk and assumption records, interface and data evidence, verification results, and an action log. This is a menu, not a compulsory document pack.

### Worked examples

Online Store checkout continues the thread from Chapters 25 to 27. Horizon Bank cross-border payment shows how stronger regulatory, control and operational concerns widen participation and evidence.

### Source requirements

Architecture-description terminology follows ISO/IEC/IEEE 42010:2022. Quality-attribute questions build on the Software Engineering Institute scenario structure introduced in Chapter 25. Cybersecurity governance and risk treatment are informed by the National Institute of Standards and Technology (NIST) Cybersecurity Framework 2.0. The review workflow and outcome labels are the author's recommendations.

## manuscript/part-04-architecture-lifecycle/29-operations-support.md

### Required models and artefacts

A proportionate operational set can include an operational context, service ownership record, deployment and dependency view, observability view, service objectives, alert catalogue, runbooks, incident sequence, recovery view, data lineage and reconciliation procedure. This is a menu, not a compulsory pack.

### Worked examples

Online Store checkout continues the lifecycle thread. Horizon Bank outgoing payments illustrates stronger integrity, continuity, security and support concerns.

### Source requirements

Service-level indicator and objective guidance is based on Google's official Site Reliability Engineering material. Incident response follows National Institute of Standards and Technology (NIST) Special Publication 800-61 Revision 3 at a high level. Recovery terminology uses NIST SP 800-34 Revision 1 informatively. Observability concepts use official OpenTelemetry documentation. The model set and stage gate are author recommendations.

## manuscript/part-04-architecture-lifecycle/30-change-migration.md

### Required models and artefacts

A useful migration package normally includes a dated current-state baseline, target architecture, one or more transition architectures, dependency map, wave plan, data migration and reconciliation plan, cutover runbook, fallback plan, readiness evidence, communication and training plan, risk and benefit records, and decommissioning checklist.

The package should be proportionate. A configuration change may need only a short decision record and runbook. A bank-platform migration needs several linked views and named authorities.

### Worked examples

The main worked example follows one Horizon Bank payment-platform migration wave. A separate Online Store identity-service exercise asks you to transfer the method to different constraints.

### Source requirements

Official ArchiMate, National Institute of Standards and Technology (NIST) contingency-planning and risk-governance sources establish the factual boundaries. The chapter's intake fields, stage gates, wave template and model-set recommendations are author guidance, not requirements from those sources.

## manuscript/part-05-bian-case-study/31-bian-essentials.md

### Source requirements

Every exact BIAN object must be verified against official BIAN 14.0 material. The mapping record must preserve the source, version, rationale, record status, confidence and verification status. BIAN statements in this chapter use the official Service Landscape page, BIAN 14.0 release material and the current BIAN repository. [BIAN-SERVICE-LANDSCAPE-14] [BIAN-14-CORE-CONCEPTS-PV31]

## manuscript/part-05-bian-case-study/32-how-a-bank-works.md

### Source requirements

Official banking, accounting, prudential and resilience sources support the general concepts. Jurisdiction-specific rules remain outside this author model unless a legal entity and jurisdiction are stated. [BCBS-CORE-PRINCIPLES-2024-PV32] [IFRS-CONCEPTUAL-FRAMEWORK-2018] [BCBS-OPERATIONAL-RESILIENCE-2021]

## manuscript/part-05-bian-case-study/33-enterprise-business-architecture.md

### Source requirements

Official business-architecture guidance supports the use of capability and value-stream views. BIAN 14.0 supplies a separate banking reference architecture. Horizon Bank's taxonomy, identifiers, boundaries and ownership choices are fictional author models. [OPEN-GROUP-BIZARCH-GUIDES-2022] [BIAN-SERVICE-LANDSCAPE-14]

## manuscript/part-05-bian-case-study/34-application-integration-landscape.md

### Required models and artefacts

This chapter uses `applications.md`, `interfaces.md`, `external-networks.md`, `systems-of-record.md`, `technology-resilience.md` and the master coverage matrix. At this checkpoint they contain 90 logical applications, 106 typed interfaces and 17 logical external-network classes.

`FIG-34-01 Horizon Bank application and integration landscape` now implements its author-approved specification as editable source and an SVG export.

### Source requirements

The portfolio structure and application boundaries are a Horizon Bank author model. Basel Committee guidance supports the need to map dependencies, third parties and technology across critical operations, but it does not prescribe this application decomposition. [BCBS-OPERATIONAL-RESILIENCE-2021]

BIAN 14.0 is a reference for banking responsibilities. It does not determine the number of applications, interfaces, teams, databases or deployable services in this fictional bank. [BIAN-SERVICE-LANDSCAPE-14]

## manuscript/part-05-bian-case-study/35-information-data-architecture.md

### Required models and artefacts

This chapter uses `data-domains.md`, `systems-of-record.md`, `applications.md`, `interfaces.md`, `accounting-events.md`, `reconciliations.md`, `controls.md` and the master coverage matrix.

`FIG-35-01 Horizon Bank data-domain and authority map` now implements its author-approved specification as editable source and an SVG export.

### Source requirements

BCBS 239 supplies an official reference for governance, data architecture, aggregation, risk reporting, reconciliation and validation. Its original scope is not assumed for every fictional Horizon Bank entity. [BCBS-239]

World Wide Web Consortium (W3C) provenance concepts support the distinction between an entity, the activity that produced or transformed it, and the responsible agent. This chapter uses the general provenance idea, not the full PROV notation. [W3C-PROV-DM-2013]

BIAN 14.0 supplies versioned reference semantics. Horizon Bank remains accountable for its local concepts, authority and physical implementation. [BIAN-SERVICE-LANDSCAPE-14]

## manuscript/part-05-bian-case-study/36-technology-security-resilience.md

### Required models and artefacts

This chapter uses `technology-resilience.md`, `critical-operations.md`, `applications.md`, `interfaces.md`, `external-networks.md`, `controls.md`, `reconciliations.md` and `scenario-catalogue.md`.

`FIG-36-01 Horizon Bank critical-operation dependency map` now implements its author-approved specification as editable source and an SVG export.

### Source requirements

Basel Committee guidance supports critical-operation dependency mapping, third-party management, business continuity, incident management and resilient information and communication technology. Horizon Bank's classes and dependencies remain an author model. [BCBS-OPERATIONAL-RESILIENCE-2021]

National Institute of Standards and Technology (NIST) sources support cybersecurity risk-management, zero-trust and historical contingency-planning concepts. They are not presented as jurisdiction-neutral banking obligations. [NIST-CSF-2.0] [NIST-SP-800-207] [NIST-SP-800-34R1]

OpenTelemetry documentation supplies current terminology for traces, metrics, logs and telemetry pipelines. Horizon Bank's platform choice remains fictional. [OPENTELEMETRY-DOCS-2026]

## manuscript/part-05-bian-case-study/37-customer-party-onboarding.md

### Required models and artefacts

This chapter uses the governed Horizon Bank business-domain, capability, organisation, application, interface, data, system-of-record, control, reconciliation, resilience and scenario catalogues. Its domain records are `HB-DOM-010 Customer, Party, Sales and Service`, `HB-DOM-011 Party and Customer Management`, `HB-DOM-012 Customer Acquisition and Onboarding`, `HB-DOM-013 Sales and Relationship Management` and `HB-DOM-014 Customer Servicing and Exit`.

The capability trace uses `HB-CAP-010 Customer, Party, Sales and Service Management`, `HB-CAP-011 Party Identity Management`, `HB-CAP-012 Customer Relationship Management`, `HB-CAP-013 Customer Onboarding`, `HB-CAP-014 Customer Due-Diligence Coordination`, `HB-CAP-015 Prospect and Lead Management`, `HB-CAP-016 Sales Opportunity Management`, `HB-CAP-017 Relationship Planning`, `HB-CAP-018 Customer Servicing` and `HB-CAP-019 Complaint, Redress and Customer Exit Management`. These records relate to `HB-VS-01`, `HB-PROC-01` and `HB-SCN-01`.

The primary operating trace is to `HB-ORG-07 Customer, Sales, Channels and Service`. `HB-ORG-14 Compliance, Financial Crime and Conduct` provides independent oversight of customer due diligence and screening, while `HB-ORG-15 Banking Operations` performs authorised exceptions and fulfilment work. `HB-ORG-17 Data and Analytics` supports governed party-data ownership and quality. These organisational records identify responsibility; they do not imply that one team owns the whole relationship lifecycle.

No new diagram source is created in this drafting pass. Existing onboarding figures in earlier chapters may be reused during the later integration review; any new Chapter 37 figure requires a registered, author-approved specification first.

### Worked examples

The worked example follows a retail prospect who starts online, supplies identity evidence, is screened and risk assessed, becomes a customer, receives digital access and later requests a change of address. It is a Horizon Bank author model, not a statement of one country's legal procedure.

### Source requirements

The Financial Action Task Force (FATF) Recommendations provide the international customer due-diligence baseline used here. Exact evidence, thresholds, timing, privacy duties and reporting obligations depend on the legal entity and jurisdiction. [FATF-RECOMMENDATIONS-2025]

BIAN 14.0 is used only as a versioned reference vocabulary. Horizon Bank has not yet verified exact customer-domain Service Domain candidates in `bian-mapping-register.md`, so this chapter does not invent them. [BIAN-SERVICE-LANDSCAPE-14]

## manuscript/part-05-bian-case-study/41-payments.md

### Required models and artefacts

- Governed payment domain, capability and process records.
- Logical application, interface and external-network catalogues.
- Payment-state, data-authority, accounting-event and reconciliation views.
- Control, critical-operation and technology-resilience records.

The governed operating trace starts with `HB-ORG-111 Payments Director Role` for payment propositions and network participation. `HB-ORG-28 Payment and Card Operations` performs clearing, settlement and investigation work. `HB-ORG-14 Compliance, Financial Crime and Conduct` provides independent financial-crime oversight, while `HB-ORG-12 Finance, Accounting, Tax and Reporting` owns accounting policy, books and financial control. These responsibilities meet at controlled hand-offs; none owns the whole payment lifecycle.

No new diagram source is required in this drafting pass. A later visual must follow the specification-first approval workflow.

### Source requirements

Payment terminology uses official CPMI material. Banking Industry Architecture Network (BIAN) statements use the governed BIAN 14.0 note. Network, finality, legal and accounting choices remain Horizon Bank assumptions until verified for the applicable arrangement.

## manuscript/part-05-bian-case-study/42-cards-acquiring.md

### Required models and artefacts

- Governed card product hierarchy, capability and process records.
- Issuer, processor, acquirer, interface and external-network catalogues.
- Card-state, data-authority, accounting-event and reconciliation views.
- Fraud, dispute, security and resilience control records.

The governed operating trace assigns proposition accountability to `HB-ORG-112 Cards Portfolio Owner Role`. `HB-ORG-28 Payment and Card Operations` performs card clearing, settlement, disputes and merchant funding. `HB-ORG-14 Compliance, Financial Crime and Conduct` provides independent fraud and conduct oversight, while `HB-ORG-12 Finance, Accounting, Tax and Reporting` owns accounting and financial control. Issuer and acquirer profit accountability remains a recorded organisational gap.

No new diagram source is required in this drafting pass. A later visual must follow the specification-first approval workflow.

### Source requirements

Card-data-security claims use official PCI Security Standards Council material. Banking Industry Architecture Network (BIAN) claims use the governed BIAN 14.0 note. Scheme membership, transaction rules, deadlines and legal duties remain unverified Horizon Bank assumptions.

## manuscript/part-05-bian-case-study/43-corporate-cash-trade.md

### Required models and artefacts

- Governed corporate, cash-management and trade-finance domain records.
- Corporate relationship, mandate, cash-structure and instrument-lifecycle views.
- Logical applications, typed interfaces and external-network records.
- Exposure, accounting-event, reconciliation, control and resilience records.

The governed operating trace assigns corporate propositions and relationship outcomes to `HB-ORG-09 Business and Corporate Banking`. `HB-ORG-113 Trade Finance Director Role` is accountable for trade-finance products and instruments. `HB-ORG-30 Trade, Treasury and Securities Operations` performs document, settlement and asset-servicing work, while `HB-ORG-28 Payment and Card Operations` executes the related payment lifecycle. Product pricing remains governed through `HB-ORG-27 Product, Proposition and Pricing`.

No new diagram source is required in this drafting pass. A later visual must follow the specification-first approval workflow.

### Source requirements

Documentary-credit practice uses official International Chamber of Commerce (ICC) guidance where cited. Banking Industry Architecture Network (BIAN) claims use the governed BIAN 14.0 note. Instrument rules, law, tax, pooling and network decisions remain unverified Horizon Bank assumptions.

## manuscript/part-05-bian-case-study/44-wealth-securities-custody.md

### Required models and artefacts

- Governed wealth, investment, securities, custody and asset-servicing records.
- Client-mandate, order-state, position-authority and entitlement views.
- Logical applications, typed interfaces and market-network boundaries.
- Accounting-event, reconciliation, control, critical-operation and resilience records.

The governed operating trace assigns wealth, investment and custody propositions to `HB-ORG-10 Wealth, Investments and Securities`. `HB-ORG-114 Securities Director Role` is accountable for custody, settlement and asset-servicing outcomes. `HB-ORG-30 Trade, Treasury and Securities Operations` performs post-trade and asset-servicing work, while `HB-ORG-14 Compliance, Financial Crime and Conduct` provides independent conduct oversight. `HB-ORG-12 Finance, Accounting, Tax and Reporting` owns the resulting financial records.

No new diagram source is required in this drafting pass. A later visual must follow the specification-first approval workflow.

### Source requirements

Suitability and client-asset claims use official International Organisation of Securities Commissions (IOSCO) material. Payment and securities settlement terminology uses Committee on Payments and Market Infrastructures (CPMI) material. Banking Industry Architecture Network (BIAN) statements use the governed BIAN 14.0 note. Jurisdiction, market, custody-chain and tax duties remain unverified Horizon Bank assumptions.

## manuscript/part-05-bian-case-study/45-treasury-markets-alm.md

### Source requirements

Current treasury and BIAN claims use official primary sources. Horizon Bank structures are identified as an author model, and jurisdiction-specific thresholds remain deferred.

## manuscript/part-05-bian-case-study/46-finance-accounting-gl.md

### Source requirements

Accounting, risk-data and BIAN claims use official primary sources. The chapter separates official principles from Horizon Bank design recommendations and does not infer jurisdictional applicability.

## manuscript/part-05-bian-case-study/47-risk-compliance-financial-crime.md

### Source requirements

Risk, financial-crime, assurance and BIAN claims use official primary sources. Jurisdiction-specific obligations and the fictional bank's design choices are not presented as universal requirements.

## manuscript/part-05-bian-case-study/48-channels-workflow-shared-services.md

### Source requirements

Identity, accessibility, security, resilience and BIAN claims use official primary sources. The chapter does not claim a legal conformance level or control applicability for an unspecified jurisdiction.

## manuscript/part-05-bian-case-study/49-bian-mapping-method.md

### Source requirements

BIAN concepts and versions use official BIAN sources. Horizon Bank mappings are fictional author models. An exact Service Domain name, operation or relationship is not treated as verified unless the BIAN 14.0 artefact has been inspected and the evidence recorded [BIAN-14-MAPPING-PV49-52].

## manuscript/part-05-bian-case-study/50-application-service-team-boundaries.md

### Source requirements

BIAN concepts use official BIAN sources. The Horizon Bank logical estate and all proposed implementation choices are fictional author models. BIAN material can inform responsibility boundaries, but it does not establish the bank's physical application, service, database, deployment or team structure [BIAN-14-MAPPING-PV49-52].

## manuscript/part-05-bian-case-study/51-apis-events-batch-files.md

### Source requirements

BIAN, OpenAPI, CloudEvents and AsyncAPI claims use official sources. Horizon Bank contracts, interfaces and external networks are fictional author models. The catalogue records logical exchanges and does not assert membership of a named scheme, provider or market infrastructure [BIAN-14-MAPPING-PV49-52] [OPENAPI-3.2-PV51] [EVENT-CONTRACTS-PV51].

## manuscript/part-05-bian-case-study/52-deployment-security-resilience-ops.md

### Source requirements

Security, observability, Kubernetes and operational-resilience claims use official sources. Horizon Bank deployment classifications and recovery choices are fictional author models. No architecture record invents a physical product, region, node count, impact tolerance, Recovery Time Objective (RTO) or Recovery Point Objective (RPO) [NIST-ZERO-TRUST-PV52] [OPENTELEMETRY-PV52-2026] [KUBERNETES-DEPLOYMENT-PV52-2026] [BCBS-RESILIENCE-PV52].

## manuscript/part-05-bian-case-study/53-legacy-modernisation.md

### Required models and artefacts

A credible transition needs more than a roadmap. The minimum set is:

- current, transition and target responsibility views;
- application and interface catalogues with architecture state;
- authoritative-data assignments and lineage;
- a migration inventory with record counts, states and exceptions;
- a dependency and critical-operation view;
- reconciliation, cutover, rollback and decommissioning plans;
- an architecture decision record for each material trade-off; and
- evidence that every temporary component has an owner and an exit condition.

The governed sources are the Horizon Bank application, interface, system-of-record, reconciliation, control, critical-operation, technology-resilience and scenario catalogues.

### Worked examples

The main example modernises payment execution around current applications `HB-APP-033 Payment Initiation Service`, `HB-APP-035 Payment Routing and Clearing` and `HB-APP-036 Settlement and Nostro Management`, while introducing target application `HB-APP-034 Payment Orchestration`. This is a fictional design choice. It does not imply that a real bank should use the same boundary.

### Source requirements

The chapter uses Basel Committee guidance to establish that material technology change belongs inside operational-risk and resilience governance [BCBS-OP-RISK-2021] [BCBS-OPERATIONAL-RESILIENCE-2021]. The transition method, wave structure and Horizon Bank decisions are author recommendations. Banking Industry Architecture Network (BIAN) mappings remain candidates under version 14.0 and do not prescribe deployment units [BIAN-SERVICE-LANDSCAPE-14].

## manuscript/part-05-bian-case-study/54-governance-ownership-repository.md

### Worked examples

The chapter uses a proposed change to `HB-APP-034 Payment Orchestration` and an update to candidate mapping `HB-BIAN-02 Payment Responsibility Candidate`. It also uses the product-and-price scenario `HB-SCN-20 Change a Product and Price Safely` to show that repository governance must connect business approval and technology adoption.

### Source requirements

Basel Committee guidance supports clear governance responsibilities, board and senior-management oversight, risk governance and independent control functions [BCBS-CORPORATE-GOVERNANCE-2015]. The exact Horizon Bank roles, forums, record types and workflow are fictional author-model choices. Banking Industry Architecture Network (BIAN) Service Landscape 14.0 is the version baseline for candidate mappings [BIAN-SERVICE-LANDSCAPE-14].

## manuscript/part-05-bian-case-study/55-measures-quality-gates.md

### Worked examples

The chapter audits `HB-SCN-09 Execute an Immediate Domestic Payment` and compares it with the present master coverage matrix. It also samples `HB-SCN-16 Close the Books and Submit a Regulatory Return` to show why accounting, reconciliation and reporting lineage need their own evidence.

### Source requirements

The Basel Committee on Banking Supervision (BCBS) principles numbered 239 support attention to governance, data architecture, accuracy, completeness, timeliness, reconciliation and validation in risk data aggregation and reporting [BCBS-239]. Basel operational-resilience guidance supports mapping critical operations and dependencies and testing continuity [BCBS-OPERATIONAL-RESILIENCE-2021]. Corporate-governance guidance supports clear decision rights and independent challenge [BCBS-CORPORATE-GOVERNANCE-2015]. The measures, gates and audit procedure below are author recommendations for Horizon Bank. Banking Industry Architecture Network (BIAN) mappings are governed separately.

## manuscript/part-05-bian-case-study/56-integrated-scenarios-reference.md

### Worked examples

Four scenario patterns are used:

- relationship to deposit and payment, combining `HB-SCN-01`, `HB-SCN-04` and `HB-SCN-09`;
- corporate trade finance, using `HB-SCN-03`;
- investment and custody, combining `HB-SCN-13` and `HB-SCN-14`; and
- financial close and recovery, using `HB-SCN-16` and `HB-SCN-19`.

All are Horizon Bank author models. They deliberately avoid country-specific law, vendors, volumes and unapproved quantitative service targets.

### Source requirements

BIAN Service Landscape 14.0 is the version basis for the candidate mapping register [BIAN-SERVICE-LANDSCAPE-14]. Exact BIAN objects remain unverified where the register says so. Basel Committee on Banking Supervision (BCBS) operational-resilience guidance supports critical-operation and dependency thinking [BCBS-OPERATIONAL-RESILIENCE-2021]. BCBS 239 supports governed data, lineage, reconciliation and reporting concerns [BCBS-239]. Scenario composition and notation selection are author recommendations.

## manuscript/part-06-practical-reference/57-choose-the-right-diagram.md

### Required models and artefacts

No new figure is needed. The working artefact is a five-line selection record kept beside the diagrams it justifies: the architecture question; the audience and the decision they own; the decision date; the abstraction level and primary notation, with a reason for each; and the complementary views, each with the question it adds. It takes five minutes and prevents most unreviewable diagrams.

### Worked examples

The Simple Online Store gives first exposure: a checkout failure whose cause is unknown. Horizon Bank gives the realistic case: introducing the proposed `HB-APP-034 Payment Orchestration` into the estate supporting `HB-PROC-04 Execute and Settle Payments`.

### Source requirements

Notation facts come from primary sources: the Object Management Group (OMG) for the Unified Modeling Language, Business Process Model and Notation (BPMN) and Decision Model and Notation (DMN); The Open Group for ArchiMate; the official C4 documentation; ISO/IEC/IEEE 42010:2022 for views and viewpoints; and Kruchten's 1995 paper for the multiple-view argument. The selection method itself is author guidance.

## manuscript/part-06-practical-reference/59-diagram-quality-guidelines.md

### Required models and artefacts

This chapter produces no figure. It produces four artefacts a team should hold instead: a written diagram standard with numeric thresholds, a legend convention, a review ledger with one row per figure, and an automated check that measures the exported file.

### Worked examples

The Simple Online Store supplies the small failures, using Web Application, API Application, Order Database, Notification Worker, Payment Provider System and Delivery Partner System. Horizon Bank supplies the realistic ones, using `HB-APP-033` Payment Initiation Service, `HB-APP-034` Payment Orchestration, `HB-APP-035` Payment Routing and Clearing, the interface `HB-INT-015`, the control `HB-CTRL-14` and `HB-EXT-003` Immediate Payment Network.

### Source requirements

Contrast and colour requirements come from the W3C Web Content Accessibility Guidelines 2.2, cited by success-criterion number and level. Prevalence figures come from the United States National Eye Institute and from Okabe and Ito. View and viewpoint vocabulary follows ISO/IEC/IEEE 42010, and notation conformance is referred to the Object Management Group, The Open Group and the official C4 documentation. The rubric and thresholds are author guidance.

## manuscript/part-06-practical-reference/60-common-modelling-mistakes.md

### Required models and artefacts

This reference chapter produces no new diagram. It uses four author instruments: a defect description per mistake, a fast triage table, a defect register, and a review checklist.

### Worked examples

The worked review uses a Horizon Bank retail payment view drawn from the bank's application and interface catalogues. The exercise uses the Simple Online Store. Both are deliberately flawed, because a corrected diagram teaches the standard but not the diagnosis.

### Source requirements

Claims about what a notation requires come from primary sources: the Object Management Group for UML and BPMN, official C4 documentation, The Open Group for ArchiMate, the World Wide Web Consortium for accessibility, and ISO/IEC/IEEE 42010 for architecture-description vocabulary. The detection tests, triage table and severity judgements are author guidance.

## manuscript/part-06-practical-reference/61-modelling-tools-diagrams-as-code.md

### Required models and artefacts

This chapter produces no new figures. Its artefacts are comparison tables, three runnable listings and a described pipeline. If you adopt the approach, you will create a figure register, one source file per figure, a renderer invocation, a committed export and a job that re-renders and compares.

### Worked examples

The Simple Online Store gives first exposure: one small architecture in three text notations. Horizon Bank gives the realistic case: a governed payment figure moving through register, specification, source, render, validation and review.

### Source requirements

This is the most perishable chapter in the book. Versions, licences and product names change between drafting and reading. Every product claim below was checked against the vendor's or standards body's own page on 6 August 2026, and the access date is stated wherever a number appears. Treat those numbers as evidence that a check was performed, not as a promise about what you will download. Where a source does not state something, this chapter says so rather than filling the gap.

## manuscript/part-06-practical-reference/63-architecture-repository-practice.md

### Required models and artefacts

A working repository needs a directory convention, an identifier scheme, registers for artefacts, sources and decisions, a status and ownership model, a review record per deliverable, and executable checks. Diagrams are the visible part and the smallest part.

### Worked examples

This book's own Git repository is the primary example, because it is a real architecture repository validated on every push. Horizon Bank supplies the traceability chain from `examples/horizon-bank/`.

### Source requirements

Nygard's original ADR article establishes what that pattern specifies, and the MADR template shows which fields arrived later. RFC 2026 supplies a precedent for supersession. The layout, identifier rules, status transitions and automation classes are author recommendations.
