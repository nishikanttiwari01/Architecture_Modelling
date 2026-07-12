---
title: "Creating BIAN-Aligned Business Scenarios"
chapter: 36
part: "part-05-bian-case-study"
status: "Ready for Author Approval"
author: "Nishikant Tiwari"
last_updated: "2026-07-12"
---

# 36. Creating BIAN-Aligned Business Scenarios

## Chapter purpose

This chapter teaches a reusable method for describing how logical banking responsibilities interact in response to a business event. It explains what a Banking Industry Architecture Network (BIAN) Business Scenario contributes, what it leaves to other models, and how Horizon Bank can govern the result.

## Reader outcomes

By the end of this chapter, you should be able to:

- explain a BIAN Business Scenario in plain language;
- distinguish it from a Business Process Model and Notation (BPMN) process, customer journey and technical sequence;
- define a scenario's objective, trigger, scope, outcomes and participating responsibilities;
- model logical interactions at a consistent level;
- separate human activities, decisions, technical calls and events into suitable complementary views;
- record candidate BIAN 14.0 mappings, evidence, gaps and ownership; and
- review a Horizon Bank scenario for false precision or implementation assumptions.

## Prerequisites and dependencies

Chapter 35 connected value stages to candidate BIAN responsibilities. Chapter 34 defined process architecture. Chapters 37 to 42 will apply the method to six banking scenarios.

## Required models and artefacts

The method uses a scenario definition record, plain-language narrative, candidate Service Domain assessment, interaction view, complementary model index and review record. `FIG-36-01` summarises the method.

## Worked examples

Horizon Bank customer onboarding provides a small example centred on a possible screening match. It deliberately does not pre-empt the complete scenario in Chapter 37.

## Source requirements

Official BIAN material supports Service Domain, Service Operation and Business Scenario terminology. BIAN Service Landscape 14.0 is the current reference version used here. Scenario scope, governance fields and complementary-model guidance are the author's practical recommendations.

## What is a BIAN Business Scenario?

In plain language, a Business Scenario is an example of logical banking responsibilities collaborating to handle a business event. It helps architects ask which responsibilities participate, what each one is asked to do and what meaningful information crosses between them.

BIAN describes Business Scenarios as archetypal interaction examples. They provide context for Service Domains and their service interactions. They are not a mandatory process for every bank. Horizon Bank must adapt the reference to its products, organisation, obligations and evidence.

A useful scenario answers:

- What business event triggers the collaboration?
- What objective and outcome are in scope?
- Which candidate Service Domains participate, and why?
- What business intent is exchanged between responsibilities?
- What alternative result or failure matters?
- Which local models explain people, decisions, process and implementation?

The audience includes banking architects, subject-matter experts, analysts, process owners and integration architects. Executives may need only the objective and main participants. Design teams need qualified exchanges and links to detailed evidence.

## Business Scenario versus BPMN process

The two views describe behaviour at different levels.

| View | Main question | Typical content | Important limit |
|---|---|---|---|
| BIAN Business Scenario | Which logical banking responsibilities interact for an event? | Candidate Service Domains and service interactions | Not a prescribed bank workflow |
| BPMN process | How does local work proceed, including participants and exceptions? | Events, tasks, gateways, pools, lanes and messages | Not an application structure |
| Customer journey | What does the customer experience? | Interactions, channels, waits and pain points | Not the complete operating process |
| Technical sequence | How do chosen systems exchange calls or messages? | Applications, interfaces, protocols and runtime order | Not logical banking responsibility |

Do not copy a Business Scenario into BPMN lanes and call the process complete. A Service Domain is not automatically a person, department, process step, application or microservice. The relationship between local work and logical responsibility is frequently many-to-many.

## Begin with objective, trigger and outcome

Write one sentence before selecting Service Domains:

> When **trigger** occurs, Horizon Bank needs to **objective**, resulting in **outcome**, within **scope**.

For the worked example: when onboarding screening returns a possible match, Horizon Bank needs to obtain an authorised disposition and preserve evidence, resulting in clear continuation or termination of the onboarding case, within retail onboarding.

The trigger is a business event, not necessarily a technical event name. `Possible match returned` is understandable. `HTTP 200 received` belongs in an interface view. Define successful, alternative and failure outcomes. A possible match may be cleared, confirmed, returned for more evidence or left unresolved at a time boundary. Do not hide the path that operations and control reviewers most need.

Set boundaries explicitly: customer segment, product, jurisdictional assumptions, starting condition and ending condition. A reusable reference can still have a precise local scope.

## Write the narrative first

Describe the scenario in five to ten business statements without naming applications or protocols. For example:

1. Onboarding requests screening for the applicant context.
2. Screening evaluates available party and evidence information.
3. A possible match requires an authorised review.
4. The review requests more evidence or records a disposition.
5. Onboarding receives the disposition and continues or ends accordingly.
6. Required control evidence remains traceable.

The narrative reveals responsibilities before reference labels are chosen. It also gives subject-matter reviewers something readable to correct.

## Identify candidate Service Domains

Use BIAN Service Landscape 14.0 to find candidate logical responsibilities. For every candidate, record:

- exact BIAN name and version;
- responsibility relevant to this scenario;
- narrative statements it may support;
- expected interaction intent;
- local concepts that do not map cleanly;
- confidence and reviewer; and
- whether the mapping is confirmed, rejected or still candidate.

Do not invent names from memory. Do not choose a Service Domain because its label resembles an organisation team. Check its documented purpose and relevant Service Operations. A candidate may cover only part of a local responsibility. Several candidates may collaborate for one local step, and one candidate may appear more than once.

The Service Landscape is a reference structure, not an application inventory. Selecting a candidate does not authorise an API, event, database, team or deployment boundary.

## Model logical interactions

An interaction should state business intent. Prefer `request screening assessment`, `provide screening disposition` or `request supporting evidence` to `call service` or `send data`.

For each interaction record:

- source and target candidate responsibility;
- initiating business condition;
- requested or provided intent;
- important information concepts;
- expected response or later outcome;
- relationship to a Service Operation where verified; and
- uncertainty or gap.

Keep all interactions at a comparable logical level. Do not mix `establish customer relationship` with `write database row`. A compact scenario normally shows the main collaboration and one important alternative. Detailed retry, timeout and compensation behaviour belongs in process or technical views.

Sequence can help readers understand an example, but it must not imply that BIAN prescribes Horizon Bank's exact process. Number interactions when order matters to the explanatory scenario and state that the view is archetypal.

## Interaction levels

Use three consciously separated levels:

1. **Business event and outcome level:** why the collaboration exists.
2. **Logical responsibility level:** candidate Service Domains and business interaction intent.
3. **Implementation level:** applications, interfaces, events and runtime behaviour selected by Horizon Bank.

Trace between levels with qualified verbs such as `is supported in part by` and `is implemented through`. Never use `equals`. A scenario can remain useful even when the implementation changes.

## Human activities

People rarely appear as BIAN Service Domains. Human work should still be visible in the architecture set. Record roles such as Customer, Operations Analyst and Compliance Officer in the local process or responsibility model.

For a possible match, a reviewer may examine evidence, request clarification and record a disposition. Show authority, segregation of duties, escalation and workload ownership where material. Do not disguise a manual queue as a Service Domain or omit it because the reference interaction view is logical.

## Decisions

A scenario may show that a decision is needed, but repeatable decision logic belongs in Decision Model and Notation (DMN) or another governed rule artefact. The Business Scenario can state `obtain screening disposition`. A decision model can explain how inputs and policies yield `clear`, `review` or `stop`.

Link the decision result back to the process and interaction. Separate access authorisation, business approval and screening disposition. A gateway label is not sufficient governance for complex policy.

## Technical interactions

After logical interactions are understood, map them to Horizon Bank applications. Customer Onboarding Platform, Party and Customer Platform and Financial Crime Platform are controlled application names. Their mapping to candidate Service Domains must be qualified.

Use a Unified Modeling Language (UML) sequence diagram or C4 dynamic view for runtime order. Record interface contract, protocol, synchrony, timeout, retry, idempotency and operational ownership where relevant. These choices do not follow automatically from BIAN alignment.

One Service Domain may be supported by several applications. One application may support parts of several Service Domains. A Service Domain is not automatically one microservice.

## Events

Business events describe meaningful facts, such as `Screening Review Requested` or `Screening Disposition Recorded`. Before adopting a name, define producer, business meaning, source of truth, identifiers, timing and consumers.

Do not turn every interaction into an event. Some implementation exchanges may be synchronous requests. Some events may support several scenarios. Chapter 46 addresses event implementation in detail.

## Information, controls and evidence

List the information concepts needed for each interaction, such as Party, Identity Evidence, Screening Request, Screening Result and Disposition. Do not treat the BIAN Business Object Model as Horizon Bank's physical schema.

Connect control objective, point of operation, owner and evidence. For the possible-match scenario, evidence may include request context, match details, reviewer identity, disposition, reason and timestamps, subject to policy and jurisdiction. These are local design concerns, not universal BIAN requirements.

## A reusable scenario template

| Section | Minimum content |
|---|---|
| Identity | Scenario ID, name, owner, status and version |
| Purpose | Objective, stakeholder value and business event |
| Scope | Start, end, products, segments and assumptions |
| Outcomes | Success, alternatives and failures |
| Narrative | Short numbered business statements |
| Reference mapping | BIAN version, candidate Service Domains, rationale and gaps |
| Interactions | Source, target, intent, information and response |
| People and decisions | Roles, authority, human work and decision references |
| Local process | BPMN or responsibility-view link |
| Implementation | Applications, interfaces, events and deployment links |
| Controls and measures | Objectives, evidence, owners and indicators |
| Governance | Reviewers, decisions, open questions and change history |

`FIG-36-01` shows how these artefacts fit together.

![Horizon Bank BIAN Business Scenario method](../../diagrams/exported/svg/FIG-36-01-horizon-bank-business-scenario-method.svg)

**Figure 36.1: Horizon Bank BIAN Business Scenario method.** A scoped event leads to a business narrative, candidate BIAN 14.0 responsibilities and a logical interaction view. Separate models explain people, process, decisions and implementation before evidence is reviewed and recorded.

## Validation and governance

Review the scenario with banking, process, data, control and technology representatives. Ask whether the trigger and outcomes are clear, candidate responsibilities match their documented purpose, exchanges carry meaningful intent and alternative outcomes are visible.

Validate logical mappings against BIAN versioned sources and local mappings against repository evidence. Record disagreements instead of forcing consensus. A gap can reveal a local requirement, an incorrect candidate or necessary complementary responsibility.

Give the scenario an owner and review cycle. When BIAN, policy, process or implementation changes, perform impact analysis across linked models. A diagram export is not the governed scenario by itself.

## Common mistakes

- Starting with Service Domain names instead of a business event.
- Treating a reference scenario as Horizon Bank's prescribed process.
- Using Service Domains as BPMN lanes, teams, applications or microservices.
- Mixing logical intent with API endpoints and database writes.
- Omitting human review, authority and work queues.
- Hiding rejection, timeout, referral and recovery outcomes.
- Putting detailed decision logic into interaction labels.
- Inventing Service Domain or Service Operation names.
- Claiming alignment without version, rationale, gaps and reviewer.
- Keeping only a picture with no governed scenario record.

## Chapter summary

A BIAN Business Scenario explains archetypal interactions among selected logical banking responsibilities for an event. Horizon Bank must frame the event, assess candidates, model business intent and use complementary views for people, process, decisions and implementation. Qualified traceability preserves the distinctions.

## Completion checklist

- [ ] Objective, trigger, scope and outcomes are explicit.
- [ ] A plain-language narrative exists before reference mapping.
- [ ] Candidate Service Domains are verified against BIAN 14.0.
- [ ] Interaction labels express business intent at one level.
- [ ] Human activities and authority appear in a local model.
- [ ] Decision logic is governed separately where needed.
- [ ] Applications, interfaces and events remain implementation choices.
- [ ] Controls, evidence, measures and alternative outcomes are linked.
- [ ] Mappings include version, rationale, confidence, gaps and reviewer.
- [ ] No Service Domain is treated as a process step or microservice.

## Key takeaways

- Begin with the business event and outcome, not reference labels.
- Business Scenarios show logical responsibility interactions.
- They are archetypal examples, not prescribed bank processes.
- BPMN, DMN, journey and technical views answer complementary questions.
- Service Domain mappings are candidate, versioned and often many-to-many.
- Human work, decisions, controls and exceptions must not disappear.
- Implementation evidence can correct the logical model.
- Govern the scenario as linked repository content, not one picture.

## Practical exercise

Create a scenario definition for Horizon Bank when an outgoing payment requires repair. Write the trigger, objective, scope, success and alternative outcomes, then five narrative statements. Identify three candidate Service Domains only after checking BIAN 14.0 and record why each is relevant.

Add four logical interactions, one human activity, one decision reference, two information concepts, two controls and three measures. Name the separate BPMN and technical views you would create. Review your work for invented BIAN terms, mixed abstraction and accidental Service-Domain-to-microservice equivalence.

## Review checklist

- [ ] Plain language precedes formal terminology.
- [ ] Business Scenario, BPMN, journey and technical sequence are distinct.
- [ ] The audience and abstraction level are explicit.
- [ ] Horizon Bank application names match controlled examples.
- [ ] BIAN claims use registered official sources.
- [ ] Common mistakes and the exercise are actionable.
- [ ] The figure is original, page-readable and remains at `Review`.
- [ ] British English is used, acronyms are defined and no em dashes remain.

## References and further reading

- BIAN, [Service Landscape 14.0](https://bian.org/deliverables/service-landscape/), February 2026, accessed 12 July 2026.
- BIAN, [BIAN Portal](https://bian.org/bian-portal/), including Business Scenario Designer, accessed 12 July 2026.
- BIAN, *How-to Guide, Introduction to BIAN*, version 7.0, 2018, registered under `research/bian/`.
- Object Management Group, [Business Process Model and Notation 2.0.2](https://www.omg.org/spec/BPMN/), January 2014.
