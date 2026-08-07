---
title: "How to Choose the Right Diagram"
chapter: 57
part: "part-06-practical-reference"
status: "Ready for Author Approval"
author: "Nishikant Tiwari"
last_updated: "2026-08-06"
---

# 57. How to Choose the Right Diagram

## Chapter purpose

Give a repeatable, question-first method for selecting the smallest set of models that makes a real decision reviewable. This chapter opens the reference part and works alone: a reader with a meeting tomorrow and no time for Parts II and III should still choose well.

## Reader outcomes

By the end of this chapter, you should be able to:

- turn a vague request for "a diagram" into an architecture question that could be contradicted;
- name the audience, decision and deadline that constrain the answer;
- pick one abstraction level and keep a diagram inside it;
- select one primary notation and defend it against nearby alternatives;
- add complementary views only where they answer something the first view cannot; and
- review a model set for gaps and unnecessary detail before drawing.

## Prerequisites and dependencies

Chapter 2, *Model, View and Viewpoint*, supplies the vocabulary used here. Part II describes each notation, and Part III works through subject areas such as processes, software structure, data, security and decisions. This chapter compresses those into a selection method rather than repeating notation detail. Chapter 58, *Minimum Diagram Sets*, applies the method to whole project types; Chapters 59 and 60 deal with how well a diagram is drawn, a separate question.

## Required models and artefacts

No new figure is needed. The working artefact is a five-line selection record kept beside the diagrams it justifies: the architecture question; the audience and the decision they own; the decision date; the abstraction level and primary notation, with a reason for each; and the complementary views, each with the question it adds. It takes five minutes and prevents most unreviewable diagrams.

## Worked examples

The Simple Online Store gives first exposure: a checkout failure whose cause is unknown. Horizon Bank gives the realistic case: introducing the proposed `HB-APP-034 Payment Orchestration` into the estate supporting `HB-PROC-04 Execute and Settle Payments`.

## Source requirements

Notation facts come from primary sources: the Object Management Group (OMG) for the Unified Modeling Language, Business Process Model and Notation (BPMN) and Decision Model and Notation (DMN); The Open Group for ArchiMate; the official C4 documentation; ISO/IEC/IEEE 42010:2022 for views and viewpoints; and Kruchten's 1995 paper for the multiple-view argument. The selection method itself is author guidance.

## Start with the architecture question

A diagram is an answer, and you cannot choose an answer before you know the question. That rule is easy to state and routinely ignored: most weak architecture diagrams exist because someone asked for a picture rather than for a decision.

Kruchten opened his 1995 paper on the "4+1" view model by noting that a single diagram is usually asked to carry more than it can express, so its boxes end up meaning running programs, source code, physical computers and logical groupings at once, and its arrows compilation dependencies, control flow and data flow at once [KRUCHTEN-4PLUS1-1995]. Thirty years later that is still the commonest defect in architecture drawings, and it is a selection failure, not a drawing failure.

> **Architecture question:** A statement of what someone needs to know, phrased so that a reasonable person could disagree with the answer.

Apply two tests. Could the answer be wrong? "Show the system" cannot be wrong; "which application holds authority over payment status" can. Would anyone act differently depending on the answer? If not, the model is decoration.

Sharpening creates most of the value. "Draw the payments architecture" becomes "which application holds authority over an instruction between acceptance and clearing, and where does that authority change hands". If you cannot sharpen the request, the problem is not diagram selection. It is discovery, and no notation will rescue it.

## Identify audience and decision

The audience decides the vocabulary; the decision decides the evidence. "Can we handle the seasonal peak?" answered for a sponsor is a one-page dependency and risk view. Answered for the delivery team it is a runtime interaction view with named bottlenecks.

Ask who must act, what they may decide, and when. The deadline matters more than beginners expect: a decision needed on Thursday cannot rest on a six-week repository clean-up.

| Audience | Decision they usually own | Evidence they need | What to leave out |
|---|---|---|---|
| Executive sponsor | Fund, defer or stop | Outcome, scope, dependency risk, order-of-magnitude cost | Component names, protocols, schemas |
| Business or product owner | Whether behaviour matches the intended service | Steps, responsibilities, waits, exceptions | Deployment topology, class structure |
| Delivery team | How to build the next increment | Runnable parts, responsibilities, interfaces, data ownership | Enterprise capability hierarchy |
| Security or risk reviewer | Whether exposure is controlled | Assets, flows, trust boundaries, controls, residual risk | Screen layouts, code structure |
| Data owner | Whether meaning, authority and retention are governed | Entities, authoritative source, lineage, lifecycle | Scaling and capacity detail |

The right-hand column is the one people skip, and deciding what to leave out is what makes a view reviewable. ISO/IEC/IEEE 42010:2022 frames this formally: an architecture description addresses stakeholders' concerns through views, each governed by a viewpoint stating what the view contains and how to read it [ISO-42010]. A viewpoint is a promise about what a reader may and may not conclude.

## Select abstraction level

Abstraction level is the most useful single filter, and mixing levels is the commonest way a technically correct diagram becomes unusable. Pick the level from the decision, then hold it.

| Level | Typical element | Question it answers | Common primary notation | Symptom of mixing |
|---|---|---|---|---|
| Enterprise or landscape | Capability, value stream, application | What does the organisation do, with which major systems? | Capability map, value stream, C4 system landscape, ArchiMate | A database table sits beside a capability |
| System context | Software system, person, external system | What is in scope, and who or what does it talk to? | C4 system context, UML use case | Internal modules leak into the boundary |
| Container | Separately runnable or deployable unit, data store | What are the major runnable parts and their responsibilities? | C4 container | One class appears as a peer of a database |
| Component | Grouping behind an interface inside one container | How is one runnable part organised internally? | C4 component, UML component | Infrastructure regions appear inside it |
| Code and schema | Class, table, message, field | How is one component or structure implemented? | UML class, entity relationship diagram | Capabilities are named alongside columns |

Process work has its own ladder: process landscape, end-to-end process, subprocess, procedure. A model showing an end-to-end process alongside field validations will be argued about at the level of the fields, and the end-to-end question will go unanswered.

Two rules follow. If you cannot state a diagram's level in one word, it is mixed. And if a stakeholder keeps asking questions the diagram cannot answer, create a second view at the level their question lives on rather than adding detail to the first.

## Choose one primary notation

Pick one notation per view and let it carry the meaning. A BPMN pool and a C4 container on the same diagram will be read as the same kind of thing, and they are not.

Three questions settle the choice. What kind of thing is in question: an ability, work, a structure, information, an interaction, a placement, a rule or a risk? Is the reader business or technical? What is the smallest notation subset that answers the question?

That last question matters. C4 is deliberately small: its documentation states that not all four levels are needed and that system context and container diagrams are sufficient for most software development teams [C4-OFFICIAL]. Apply the same restraint everywhere: pool, lane, task, gateway, event and message flow before BPMN compensation and escalation. C4 is also notation independent, so it asks every diagram for a title stating diagram type and scope, plus a key explaining shapes, colours, line styles and arrow heads [C4-OFFICIAL]. A picture that needs its author present is not an architecture description.

### Nearby alternatives that are often confused

C4 against UML component diagrams: both describe software structure. UML 2.5.1 has a large structural and behavioural vocabulary [OMG-UML], which helps when interfaces and ports must be precise and hinders when a mixed audience needs a legible picture. Note that a C4 container is a separately runnable or deployable unit or data store; the official documentation warns that containerisation has led developers to associate the word with Docker, which is not the C4 abstraction [C4-OFFICIAL].

BPMN against UML activity diagrams: both show ordered work, but BPMN is the OMG standard for business processes, collaborations and process behaviour [OMG-BPMN], and its pools and lanes make responsibility visible, which is usually the business question. A UML activity diagram suits logic inside one software element.

ArchiMate against C4: ArchiMate spans business, application and technology domains alongside motivation and change concerns [OPEN-GROUP-ARCHIMATE-4], so use it when the question crosses domains. ArchiMate for one application's internals produces more notation than insight; C4 for an estate-wide business question omits the business side.

DMN against a BPMN gateway: if the rules producing a result are worth reviewing, testing or changing on their own, model them as a decision [OMG-DMN-1.5] and let the process branch on the named result, as Chapter 23, *Modelling Decisions and Business Rules*, sets out.

ERD against UML class diagram: an ERD in Chen's tradition of entities, relationships and attributes [CHEN-ER-1976] answers questions about stored information, keys, cardinality and optionality; a class diagram also carries behaviour. SysML 2.0 covers requirements, structure, behaviour and verification cases [OMG-SYSML-2.0], suiting hardware and formal requirement satisfaction.

## Add complementary views

One view is rarely enough, which is Kruchten's point: an architecture description is organised around a logical view, a process view, a development view and a physical view, illustrated by scenarios that form a fifth view and tie the others together [KRUCHTEN-4PLUS1-1995]. The names are of their time; the principle is exact. The discipline is knowing when to stop. Add a complementary view only when you can state, in one sentence, a question it answers that the primary view cannot. Four pairings earn their place most often:

- Structure plus scenario. A container view answers "what are the parts"; a sequence or dynamic view answers "what happens here, in what order, and where does it wait". Structure alone hides latency, retries and ordering.
- Process plus decision. BPMN answers who does what and what happens on failure; DMN answers how the result was derived.
- Any view plus data authority. Most integration arguments are about which system is authoritative for which information, and when.

Keep names identical across views. If one view says `Payment Orchestration` and another says `payment-orch`, reviewers will spend the meeting reconciling labels. ISO/IEC/IEEE 42010:2022 calls these links correspondences [ISO-42010], and treating them as content turns a folder of diagrams into an architecture description. The Software Engineering Institute's *Views and Beyond* guidance adds that documentation is a package including information beyond the views [SEI-VIEWS-BEYOND-2010].

Finally, colour must not be the only visual means of conveying information, indicating an action, prompting a response or distinguishing an element: that is Success Criterion 1.4.1 of the Web Content Accessibility Guidelines 2.2, at Level A [W3C-WCAG-2.2]. Pair colour with shape, label or pattern.

## Decision tree

![The five ordered steps that turn an architecture question into one diagram, with the stop condition at step one](../../diagrams/exported/svg/FIG-57-01-diagram-selection-decision-path.svg)

Figure FIG-57-01. Question-first diagram selection path. It runs the same five steps described above, in order, and marks the two places where the method tells you to stop: when no decision is blocked, and when a second question tempts you to overload the first figure.

Work down the figure once for each diagram you intend to draw. Most unreadable figures come from skipping a step rather than from choosing the wrong notation at the end of it.

Follow this in order. Step 0 is not optional.

- **Step 0. Name the decision.** Write the question, the person who must act and the date. If you cannot, stop and run discovery instead of drawing.
- **Step 1. Choose the branch matching the subject of the decision.**
  - **A. Business intent, abilities or investment position.**
    - Which abilities are needed, and how well held? Capability map, with a heat map overlay when maturity or risk must be compared, stating the scoring basis and date.
    - How does value reach a stakeholder across stages? Value stream, plus a cross-map to capabilities.
  - **B. Work performed in sequence.**
    - Do participants, hand-offs, waiting, messages or exceptions matter? BPMN with pools and lanes.
    - Is only the experience a person has across channels in question? User journey, plus a service blueprint when backstage support matters.
  - **C. Software structure.**
    - Is the boundary itself in question? C4 system context.
    - Are the major runnable parts and responsibilities in question? C4 container, the default first answer for most software questions, followed by a C4 component view for one contested container.
    - Are estate-wide relationships in question? C4 system landscape, or ArchiMate when business and technology must appear together.
  - **D. Information.** Conceptual data model while meaning is still being agreed; logical entity relationship diagram for entities, keys, cardinality and optionality; data flow or lineage view, not an ERD, for movement, transformation or authority.
  - **E. Runtime interaction.** UML sequence or C4 dynamic diagram for the order of one scenario; a state machine, not a flowchart, for one entity's lifecycle; an interface description when the contract is in question.
  - **F. Where software runs.** Logical deployment view when runtime responsibility is in question without fixing products; physical deployment view, naming the environment, when regions, zones or managed services are.
  - **G. Rules and design choices.** Decision table, with the hit policy stated, for which result applies to a combination of conditions; DMN Decision Requirements Diagram for dependencies and authority; Architecture Decision Record for a one-off design choice.
  - **H. Threat and protection.** Data flow with explicit trust boundaries, then a threat model over it; add policy decision and enforcement points when the question is who decides and who enforces.
  - **I. Change over time.** Dated current, transition and target views, as Chapter 30, *Change and Migration*, describes; a wave plan, not a roadmap bar chart, for what moves together.
- **Step 2. Fix the abstraction level** from the ladder above, write it in the diagram title, and choose one primary notation.
- **Step 3. Test the draft.** Cover the diagram and answer the question aloud. Missing facts mean the view is incomplete; surplus facts should go.
- **Step 4. Add at most two complementary views**, each with a written reason, then stop. Record assumptions as text, which is cheaper to correct than a diagram.

## Selection matrix

Treat the primary notation as a strong default, not a rule.

| Architecture question | Primary audience | Abstraction level | Primary notation | Complementary views |
|---|---|---|---|---|
| What must the organisation be able to do, and how well? | Executive sponsor | Enterprise | Capability map | Heat map overlay; value stream |
| What is in scope, and who or what does it touch? | Business and technical | System context | C4 system context | Interface catalogue |
| What are the major runnable parts and their responsibilities? | Delivery team | Container | C4 container | Dynamic view; logical deployment view |
| Who performs the work, and what happens when it fails? | Process owner | End-to-end process | BPMN | DMN decision; exception or case view |
| Which result applies to which combination of conditions? | Business rule owner | Decision logic | DMN decision table | Decision Requirements Diagram; test cases |
| What happens, in what order, in this one scenario? | Delivery and operations | Container or component | UML sequence or C4 dynamic | Interface description; state machine |
| What information exists, and who is authoritative for it? | Data owner | Logical data, then landscape | Entity relationship diagram, then data flow with authority labels | Conceptual data model; lineage view |
| Where does this run, and how does it survive failure? | Operations | Deployment | Deployment view | Failure and recovery view |
| Where does trust change, and what enforces it? | Security reviewer | Context or container | Data flow with trust boundaries | Threat model; access authorisation view |
| What changes between now and the target, in what order? | Sponsor and delivery | Landscape | Dated current, transition and target views | Wave plan; dependency map |

## Worked example

### Simple Online Store: why does checkout fail at peak?

The Online Store contains a Web Application, an API Application, an Order Database and a Notification Worker, and depends on the Payment Provider System and the Delivery Partner System. Checkout fails intermittently during promotions and nobody knows where. The request arrives as "can you draw the architecture". Sharpened: where in checkout does an order fail when the Payment Provider System is slow, and what does the Customer see? Audience: the delivery team. Decision: what to change before the next promotion, in two weeks. Level: container, because anything higher hides the failing part and anything lower hides the interaction. Primary notation: C4 container, giving one diagram of the four internal elements with labelled, directed relationships to the external systems.

A beginner can now say exactly why that is not enough: it shows structure, not order or timing. So one complementary view is added, and only one. A sequence view of the place-order scenario shows the API Application calling the Payment Provider System, the timeout it waits for, whether the order record is written before or after that call, and when the Notification Worker learns the outcome. The written reason is "the failure is about ordering and waiting, which the container view cannot express". The team stops there: no component view, because no decision depends on the API Application's internals, and no deployment view, because scaling is not yet in question. The example omits capacity, retries and fraud checks, so it cannot be used to claim the store is resilient.

### Horizon Bank: can payment orchestration be introduced safely?

Horizon Bank runs `HB-PROC-04 Execute and Settle Payments`, supported by `HB-CAP-050 Payment Management`, with `HB-APP-033 Payment Initiation Service`, `HB-APP-035 Payment Routing and Clearing` and `HB-APP-037 Payment Investigations and Exceptions` in place. The catalogue records `HB-APP-034 Payment Orchestration` as `Target` and `Proposed`, coexistence pending. One question cannot serve everyone, so the bank writes three.

| Question | Audience and decision | Level and primary notation | Complementary view | Stop rule |
|---|---|---|---|---|
| Which application is authoritative for an instruction at each stage? | Payments Operations Director; approve orchestration in principle | Landscape; data flow with authority labels over `HB-DATA-03` | Interface catalogue rows for `HB-INT-036` and `HB-INT-037` | Every stage has one named authority or an open question |
| What happens to one cross-border instruction, in what order? | Delivery and operations; is the sequence workable | Container; sequence across `HB-APP-033`, `HB-APP-034`, `HB-APP-018` and `HB-APP-020` | Failure path for a screening alert routed to `HB-APP-037` | Traceable end to end with no unnamed hop |
| What operates during coexistence, and how do we return? | Sponsor and `HB-ORG-28`; approve the first wave | Landscape; dated current, transition and target views | Wave plan with entry, exit and fallback criteria | The transition state is operable alone |

Notice what the bank does not do. It does not draw one diagram of "the payments architecture", it does not put BPMN tasks and application boxes on one canvas, and it does not use the capability map for sequencing, because a capability map has no time axis.

BIAN is relevant but not decisive. The BIAN Service Landscape supplies a reference vocabulary for banking responsibilities, and Horizon Bank keeps candidate mappings in `bian-mapping-register.md` [BIAN-SERVICE-LANDSCAPE-14]. Those mappings aid naming and coverage comparison, but they do not select a diagram, and a Service Domain is a logical responsibility, not a deployable unit.

## Quick-reference summary

The matrix says what to draw. These stop rules say when to put the pen down. A capability map is finished when every capability at its lowest shown level has an owner. A system context diagram is finished when every external dependency is named with a direction. A container diagram is finished when every container carries a one-sentence responsibility. A BPMN model is finished when exceptions and hand-offs are visible, not only the happy path. A decision table is finished when hit policy, gaps and missing-input behaviour are resolved. A sequence view is finished when the waits and failure points are visible. Beyond those points you are adding detail, not answers.

### Selection mistakes that repeat

- Drawing before the question is written, then inventing a purpose for the picture.
- Mixing abstraction levels, so a class, a container and a capability appear as peers.
- Answering a timing question with a structural diagram, then adding numbered arrows to fake sequence.
- Copying rule thresholds into a process gateway instead of referencing a governed decision.
- Publishing a target-state view with no date or status, so readers treat it as current.

## Key takeaways

- Diagram selection is a decision about evidence, not tooling: name the decision, owner and date before opening an editor.
- A question that cannot be wrong cannot be answered by a model. Sharpen it until disagreement is possible.
- Abstraction level is the strongest single filter. If you cannot name the level in one word, the diagram is mixed.
- One primary notation per view; a second set of semantics on the same canvas is not annotation but confusion. The default first answer to a software question is a container-level view, and that plus system context is enough for most teams.
- Structure cannot express order. When timing is the concern, the answer is a scenario view, not more boxes, and that second view is justified only by a written sentence saying what it adds.
- Identical element names across views are content, not tidiness. They are what lets two views be checked against each other.

## Practical exercise

`HB-ORG-28 Payment and Card Operations` reports that corporate customers using `HB-APP-006 Corporate Digital Banking` sometimes see a payment marked as sent while `HB-APP-037 Payment Investigations and Exceptions` still holds it as an open repair case. The Payments Operations Director wants a decision in three weeks on whether the status model must change.

Produce a selection record only. Do not draw anything. Write the sharpened question; the audience and the decision they own; the abstraction level in one word, with a reason; the primary notation, with a reason and one rejected alternative; at most two complementary views, each with the question it adds; and two facts you would deliberately leave out.

Review criteria: the question must be falsifiable; the level must follow from the decision, not habit; the rejected alternative must be plausible; and each complementary view must add a question the primary view cannot answer.

Suggested answer. Question: between acceptance and closure, which application is authoritative for the status a corporate customer sees, and where can that status disagree with the repair case state? Audience: the Payments Operations Director, deciding whether to change the status model. Level: landscape, because the disagreement is between applications rather than inside one. Primary notation: a data flow view over `HB-DATA-03 Account and Transaction` with authority labels at each stage; a C4 container view is the plausible alternative, rejected because it shows structure rather than which system may assert a status. Complementary views: a sequence view of one repaired payment, adding "where is the window of disagreement"; and an interface catalogue extract for `HB-INT-036` and `HB-INT-037`, adding "what does each message promise about status". Deliberate omissions: deployment topology, and the internal logic of `HB-APP-018 Name and Sanctions Screening`, because the question concerns status authority, not how a screening result is derived. A weaker answer draws one combined diagram of the estate and leaves the authority question as unresolved as before.

## Review checklist

- [ ] The architecture question is one sentence and could be answered incorrectly.
- [ ] The audience, the decision they own and the decision date are named.
- [ ] The abstraction level is stated in one word and appears in the diagram title.
- [ ] Exactly one primary notation carries the meaning in each view.
- [ ] The notation subset is the smallest that answers the question, and a plausible alternative was considered and its rejection recorded.
- [ ] Each complementary view has a written sentence saying what it adds.
- [ ] Element names are identical across all views in the set.
- [ ] Every diagram has a title, a stated scope and a legend where needed.
- [ ] Colour is never the only carrier of meaning, and current, transition and target views are dated.
- [ ] Omitted facts are recorded as assumptions rather than silently dropped.

## References and further reading

- [ISO-42010] ISO/IEC/IEEE 42010:2022, *Software, systems and enterprise, Architecture description*. Normative for stakeholders, concerns, views, viewpoints and correspondences.
- [KRUCHTEN-4PLUS1-1995] Philippe Kruchten, *Architectural Blueprints: The "4+1" View Model of Software Architecture*, IEEE Software 12(6), November 1995, pages 42 to 50. Informative; the single-blueprint failure mode and views tied by scenarios.
- [C4-OFFICIAL] C4 model official documentation, c4model.com, accessed 2026-08-06. Informative; the C4 abstractions, the guidance that only the levels adding value are needed, notation independence with a required title and key, and that a C4 container is not a Docker container.
- [OMG-UML] Object Management Group, *Unified Modeling Language*, version 2.5.1, December 2017. Normative for UML as a general-purpose modelling language.
- [OMG-BPMN] Object Management Group, *Business Process Model and Notation*, version 2.0.2, January 2014. Normative for processes, collaborations and process behaviour.
- [OMG-DMN-1.5] Object Management Group, *Decision Model and Notation*, version 1.5, August 2024. Normative for decision requirements and logic.
- [OMG-SYSML-2.0] Object Management Group, SysML specification, version 2.0, September 2025. Normative for requirements, structure, behaviour and verification cases.
- [OPEN-GROUP-ARCHIMATE-4] The Open Group, *ArchiMate 4 Specification*, 27 April 2026. Normative for ArchiMate's domains.
- [OPEN-GROUP-BIZARCH-GUIDES-2022] The Open Group, *TOGAF Series Guide: Business Capabilities V2* and *Value Streams*, 2022. Informative; capabilities and value streams as distinct.
- [WARDLEY-MAPS-OFFICIAL-2026] Simon Wardley, Wardley Maps official site, accessed 2026-08-06. Informative; component positions as assumptions.
- [CHEN-ER-1976] Peter Pin-Shan Chen, *The Entity-Relationship Model, Toward a Unified View of Data*, 1976. Informative; entity relationship modelling.
- [SEI-VIEWS-BEYOND-2010] Paul Clements and others, *Documenting Software Architectures: Views and Beyond*, second edition, Addison-Wesley Professional, 2010. Informative; documentation as a package.
- [W3C-WCAG-2.2] World Wide Web Consortium, *Web Content Accessibility Guidelines 2.2*, W3C Recommendation 5 October 2023, updated 12 December 2024. Normative for Success Criterion 1.4.1, Use of Color.
- [BIAN-SERVICE-LANDSCAPE-14] BIAN, *Service Landscape*, version 14.0, February 2026. Informative; a banking reference vocabulary, not a selection method.
