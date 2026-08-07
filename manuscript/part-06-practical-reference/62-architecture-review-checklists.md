---
title: "Architecture Review Checklists"
chapter: 62
part: "part-06-practical-reference"
status: "Ready for Author Approval"
author: "Nishikant Tiwari"
last_updated: "2026-08-06"
---

# 62. Architecture Review Checklists

## Chapter purpose

Chapter 28, *Architecture Review*, explained how to run a review. This chapter is the instrument: nine domain checklists written so a reviewer can read an item aloud, point at an artefact and record `yes`, `no` or `not applicable`.

Every item here is observable. "Is the integration design sound?" is not a checklist item: two competent people can disagree forever without either being wrong. "Every state-changing operation names its idempotency key and scope" is one, because the answer is written down or it is not.

A checklist does not make an architecture good. It makes an omission visible and gives it a name, a severity and an owner.

## Reader outcomes

By the end of this chapter, you should be able to:

- run a domain review from a checklist without inventing questions in the meeting;
- tell an observable item from an opinion item, and rewrite the second kind;
- give every finding a default severity and defend raising or lowering it;
- decide whether a finding blocks the decision or is tracked after it;
- work out which reviews should already have happened at a lifecycle stage; and
- apply the checklists to Horizon Bank payment work.

## Prerequisites and dependencies

Chapter 28, *Architecture Review*, is the method behind these lists, including the distinction between a risk, a decision, an action and an exception. Chapter 30, *Change and Migration*, supplies the wave, cutover and decommissioning vocabulary. Chapter 59, *Diagram Quality Guidelines*, sits behind the diagram checklist.

## Required models and artefacts

Three things must exist before any checklist below is useful: the artefacts under review, a finding register recording severity and owner, and agreement about which reviews are due now. The last is the one teams skip.

| Lifecycle stage | Should already have happened | Due now | May reasonably be deferred |
|---|---|---|---|
| Option selection | General diagram | Business architecture, application | Infrastructure, operational |
| Detailed design | Business architecture, application | Data, integration, security | Migration |
| Build complete | Data, integration, security | Infrastructure, operational | Migration, absent coexistence |
| Release readiness | All seven above | Operational re-check (test evidence) | None |
| Cutover authorisation | All eight above | Migration | None |
| Post-implementation | All nine | Operational re-check (production evidence) | None |

Reviews are cheap early and expensive late. A security review held after the interfaces are built produces correct findings nobody can afford, which is how review earns its reputation as an obstacle.

Each item below carries a default severity, which travels with the item rather than the reviewer who raised it.

| Severity | Meaning | Default treatment | Who may lower it |
|---|---|---|---|
| S1 | The stated decision cannot safely be made while this is open | Blocking; outcome is *revise and return* | The decision authority, with recorded rationale |
| S2 | The decision can be made if the gap closes within a bounded condition | Non-blocking condition with owner, date and closure evidence | The decision authority |
| S3 | A real gap that does not affect this decision | Tracked risk or action in the register | The accountable service owner |
| S4 | An improvement with no identified consequence | Recorded once; closed if not acted on by the next review | Any reviewer |

Classify a finding as **blocking** when one of these holds: it makes a stated critical outcome unachievable or unsafe; it removes evidence the organisation must legally or contractually produce; the fix after go-live would need customer remediation or data correction; or it invalidates the decision under review. Otherwise the finding is not blocking, however irritating it is.

A review ending in forty undifferentiated comments has failed: nobody can act on it, and the design owner will triage by taste. The Architecture Tradeoff Analysis Method shows the alternative. Separate risks from non-risks, sensitivity points and tradeoff points, then synthesise the risks into themes, each linked to the business driver it threatens [SEI-ATAM-2000]. Raise three or four themes such as "payment status has no single authority" rather than the forty instances, and hand the rest over as an editorial document.

## Worked examples

The Online Store carries the lighter illustrations, using stable names from `examples/simple-online-store/`. Horizon Bank carries the migration section and the worked example, using governed application, data, authority, control, interface and critical-operation entries from `examples/horizon-bank/`.

## Source requirements

Diagram items follow ISO/IEC/IEEE 42010:2022 and the Web Content Accessibility Guidelines. Data items follow the DAMA Data Management Body of Knowledge and the Basel principles for risk data aggregation and reporting. Security items follow OWASP threat modelling, the Application Security Verification Standard (ASVS), NIST Special Publications 800-207 and 800-53 Revision 5, and Cybersecurity Framework 2.0. Operational items follow NIST SP 800-61 Revision 3 and the Basel operational-resilience principles. An item with a source key traces to that authority. An item without one is the author's practical recommendation, not a requirement of any standard cited here.

## General diagram review

Asks whether the picture can be trusted as evidence. Three people suffice: the model author, one reviewer who did not draw it, one member of the intended audience. Most often at issue: mixed abstraction levels, an unlabelled arrow hiding a synchronous dependency, a diagram older than the last two releases.

- [ ] **S2** The diagram states its question, audience, scope boundary and the version or date of the model it was drawn from [ISO-42010].
- [ ] **S1** Every relationship carries a verb or label; no arrow reads only "uses", and no unlabelled arrow hides an interaction style that affects risk.
- [ ] **S2** Every element belongs to one declared abstraction level; a business process, an application component and a server do not appear as peers unless the viewpoint says why [ISO-42010].
- [ ] **S2** The notation is declared, and where C4 is used, "container" means a separately deployable unit or data store rather than a packaging technology [C4-OFFICIAL].
- [ ] **S2** Every identifier and acronym on the diagram resolves to an entry in the repository catalogue or the glossary.
- [ ] **S3** No meaning is carried by colour alone, and text reaches at least a 4.5:1 contrast ratio against the fill behind it [W3C-WCAG-2.2].

## Business architecture review

Asks whether the design is attached to something a business owner recognises and will fund. Attend: the capability or value-stream owner, the process owner, a business architect, and a control owner where obligations are in scope. Most often at issue: a "capability" that is really a sequence of tasks, an obligation with no named control, a benefit with no baseline.

- [ ] **S1** Every capability in scope names an accountable owner role that exists in the organisation record.
- [ ] **S1** Nothing labelled a capability is actually a sequence of tasks; where sequence matters, a process model exists.
- [ ] **S2** Each value-stream stage names the capabilities that enable it and marks primary and supporting contribution separately.
- [ ] **S2** Every process in scope names its trigger, outcome, process owner and the exception paths operations actually run.
- [ ] **S2** Each regulatory or policy obligation names the control that discharges it and the evidence that control produces.
- [ ] **S3** Where BIAN is used, each mapping records the Service Landscape version and treats a Service Domain as a semantic reference boundary rather than a deployable unit [BIAN-SERVICE-LANDSCAPE-14].

## Application review

Asks whether responsibilities are allocated cleanly and consequential choices made deliberately. Attend: the design owner, an engineer from a consuming team, an owning-team engineer who did not write the design, the portfolio owner. Most often at issue: two applications quietly claiming the same authority, a choice with no recorded rationale, no defined behaviour for a slow callee.

- [ ] **S1** Every application in scope names one accountable service owner and one responsibility statement that does not overlap another application's.
- [ ] **S1** No two applications claim authority for the same information for the same purpose and effective time.
- [ ] **S2** Every consequential choice has a decision record giving context, options considered, the decision and its consequences [NYGARD-ADR-2011].
- [ ] **S2** The container view lists every separately deployable unit and data store, and each names the team that releases it [C4-OFFICIAL].
- [ ] **S2** Every synchronous dependency states what the caller does when the callee is slow, unavailable or returns an uncertain result.
- [ ] **S3** Where a lifecycle matters, such as a payment or a case, a state model exists and every state has at least one exit.

## Data review

Asks who owns each piece of information, how long it is kept, and whether anyone can prove where a number came from. Attend: the data owner for each domain in scope, the privacy officer, the owning application architect, one reporting consumer. Most often at issue: a store with no retention period, an analytical copy that has quietly become the trusted source, a reconciliation that compares record counts and calls it agreement.

- [ ] **S1** Every store of customer data names an owning application, a data domain, a classification and a retention period [DAMA-DMBOK2-2017].
- [ ] **S1** For each information concept in scope, exactly one system of record is named, qualified by purpose, lifecycle stage, legal entity and effective time.
- [ ] **S2** Every derived, cached or analytical copy records lineage back to its authoritative source and is not treated as authoritative merely because it stores the data.
- [ ] **S2** Every critical data element used in risk or regulatory reporting has a data-quality rule, a measured result and a named owner for breaks; accuracy, completeness and timeliness are assessed separately [BCBS-239].
- [ ] **S2** Each personal-data flow names its lawful basis or consent purpose and the point at which consent is evaluated [NIST-PRIVACY-FRAMEWORK-1.0].
- [ ] **S2** Each pair of stores that must agree has a reconciliation with control totals beyond record counts, a break owner and a stated tolerance [BCBS-239].
- [ ] **S3** Deletion and archival are designed rather than assumed, including copies in caches, backups and analytical platforms.

## Integration review

Asks what crosses the boundary, under what contract, and what happens when a message arrives twice or not at all. Attend: the producing and consuming application owners, the integration platform owner, the operations representative who will be paged. Most often at issue: a state-changing operation with no idempotency story, an event with no owner or compatibility rule, an unbounded retry that turns a slow dependency into an outage.

- [ ] **S1** Every interface names producer, consumer, direction, style and a versioned contract artefact [OPENAPI-3.1.1] [ASYNCAPI-3.1.0].
- [ ] **S1** Every state-changing operation states whether it is idempotent and, if it is, names the idempotency key and the scope over which it is unique.
- [ ] **S2** Every synchronous call states a timeout, a bounded retry policy and the behaviour when retries are exhausted.
- [ ] **S2** Every event names its owning application, schema version, compatibility rule, ordering guarantee and retention period [CNCF-CLOUDEVENTS-1.0.2].
- [ ] **S2** Duplicate and out-of-order delivery are handled by design, and a test result demonstrates the handling rather than asserting it.
- [ ] **S2** Any backward-incompatible change names its deprecation window and how affected consumers are identified.

## Security review

Asks what an attacker would do and what stops them. Attend: the design owner, a security architect, the identity service owner, the control owner, and for banking flows a financial-crime representative. Most often at issue: a component trusted for its network position, a control named by product rather than enforcement point, telemetry carrying regulated data.

- [ ] **S1** A threat model exists and answers the four questions: what are we working on, what can go wrong, what are we going to do about it, and did we do a good enough job [OWASP-THREAT-MODELLING-2026].
- [ ] **S1** Trust boundaries are drawn, and no component is trusted solely because of its physical or network location [NIST-SP-800-207].
- [ ] **S1** Every protected action names where the access decision is made and where it is enforced, and the two points are distinguished [NIST-SP-800-207].
- [ ] **S1** Every human and service identity crossing a trust boundary is named, with its credential type, rotation interval and revocation route [NIST-DIGITAL-IDENTITY-800-63-4].
- [ ] **S2** Authentication, access control, data protection and security-logging requirements are stated at a declared ASVS verification level rather than by product name [OWASP-ASVS-5.0.0].
- [ ] **S2** Every identified threat maps to a control and every control maps to evidence; a control with no evidence is recorded as a risk, not as a control [NIST-SP-800-53R5] [NIST-CSF-2.0].
- [ ] **S2** Logs, traces and error messages are shown to exclude credentials, full payment-card numbers and other regulated data [PCI-DSS-4.0.1].

## Infrastructure review

Asks where the software runs, what it shares a failure with, and whether anyone has restored it. Attend: the platform engineer, the owning application architect, the resilience owner, whoever holds the cost budget. Most often at issue: redundancy inside one failure domain, a backup never restored, capacity evidence from an environment unlike production.

- [ ] **S1** Every deployable unit names its environment, its region or zone placement, and the failure domains it shares with other units [AWS-WA-RELIABILITY-2026].
- [ ] **S1** Every stateful component names its backup method, its restore method and the date of the last successful restore test [NIST-SP-800-34R1].
- [ ] **S2** Recovery time and recovery point targets are stated per service and traced to a business owner's decision rather than an infrastructure default [NIST-SP-800-53R5].
- [ ] **S2** Capacity evidence names the peak volume tested, the headroom remaining and the environment measured.
- [ ] **S2** Where workloads run on Kubernetes, the workload controller, replica count, disruption budget and health probes are stated, and a C4 container is not assumed to map to exactly one Pod [KUBERNETES-DOCS-2026].
- [ ] **S2** Every external dependency, including managed services, networks and suppliers, has a stated failure behaviour and recovery expectation.

## Operational review

Asks whether a team can tell the service is healthy, and what they do when it is not. Attend: the service owner, an engineer who carries the pager, service management, second-line risk for regulated services. Most often at issue: an alert with no named action, an objective with no owner, a degraded mode invented without business approval.

- [ ] **S1** Every service in scope has named service-level indicators and objectives, with a measurement window and an accountable owner [GOOGLE-SRE-SLO].
- [ ] **S1** Every alert names its condition, its receiving team and the runbook action; alerts with no action are removed rather than muted.
- [ ] **S2** Traces, metrics and logs for the transactions the service owns are correlatable through a shared identifier [OPENTELEMETRY-DOCS-2026].
- [ ] **S2** The incident process names severity criteria, escalation, customer communication and the route by which lessons change the design [NIST-SP-800-61R3].
- [ ] **S2** For each critical operation, the dependency map covers people, premises, applications, information, interfaces, external networks and third parties [BCBS-OPERATIONAL-RESILIENCE-2021].
- [ ] **S2** Degraded-mode behaviour is described and approved by the accountable business owner, not assumed by the technology team [BCBS-OPERATIONAL-RESILIENCE-2021].
- [ ] **S3** Change, incident and problem records reference the service inventory entry under review [BCBS-OP-RISK-2021].

## Migration review

Asks whether the middle of the change is safe, not just the destination. Attend: the cutover authority, the current and target service owners, the data owner, operations, and for payments the financial-crime control owner. Most often at issue: ambiguous data authority in the transition state, a mandatory control weakened for coexistence, a fallback plan promising rollback after irreversible external messages.

- [ ] **S1** Current, transition and target views use the same identifiers, the same boundary and a stated date.
- [ ] **S1** For every information concept both platforms touch, the transition state names which one is authoritative and from when.
- [ ] **S1** No mandatory control is bypassed, weakened or made optional to enable coexistence; any compensating measure names its authority and expiry.
- [ ] **S2** Every wave states entry criteria, exit criteria, stop conditions and the boundary beyond which fallback becomes reconciliation rather than rollback.
- [ ] **S2** Migration reconciliation names control totals beyond record counts, such as value by currency, status distribution and duplicate identifiers.
- [ ] **S2** Rehearsal used representative volume and known difficult records, not a clean sample.
- [ ] **S2** Decommissioning covers interfaces, scheduled jobs, credentials, monitoring, support queues, retained records and licences.

## Worked example

Horizon Bank is preparing the first wave of `HB-APP-034` Payment Orchestration, recorded as `Target` and `Proposed`. It routes a bounded cohort of domestic payments through the new orchestrator while `HB-APP-035` Payment Routing and Clearing serves everything else. The decision is whether that cohort may go live.

The data reviewer works through `HB-DATA-08`. `HB-SOR-08` Payment Instruction and Processing Authority governs instruction content and processing status, and `HB-APP-033` Payment Initiation Service holds authority before acceptance. The transition design does not say which component owns processing status during coexistence. That is **S1** under the migration item on ambiguous authority: an operator chasing a stuck payment has two candidate answers and no rule, and a wrong answer duplicates or abandons a customer payment.

The security reviewer checks the sanctions path. `HB-INT-026` Transaction Sanctions Screening runs from `HB-APP-018` Name and Sanctions Screening into `HB-APP-034`, and `HB-CTRL-02` Transaction Screening and Referral requires release to be prevented until screening completes. The design holds the payment and names the enforcement point, so the reviewer records a non-risk rather than leaving it unstated.

The integration reviewer finds that `HB-INT-036` Accepted Payment Command carries an idempotency key but no bound on its retry policy: **S2**, closed by a configured limit and a test.

The operational reviewer confirms a dependency map for `HB-CRIT-02` Make a Time-Critical Payment covering `HB-EXT-001` High-Value Payment Network, but the catalogue still marks the degraded-mode assumption as a design question rather than an approved position. That is **S2** at this volume, where manual repair is credible, and **S1** for any wider wave.

Finally, `HB-REC-012` Payment Instruction to Processing Status exists, but the wave plan reconciles on instruction count alone. Raised as **S2**: reconcile value by currency and status distribution too, because a count reconciles perfectly when two payments swap statuses.

The outcome is *revise and return* on the authority question, then *proceed with conditions*. Five findings, one blocking, four owned conditions. Thirty styling comments would not have been a review.

## Quick-reference summary

![Nine review types mapped to the delivery stage by which each must be complete, with a four-level severity split](../../diagrams/exported/svg/FIG-62-01-review-coverage-across-lifecycle.svg)

Figure FIG-62-01. Which review must have happened by which stage. Read a column as everything due by the end of that stage, or a row as one review type.

The severity band is the part most review processes lack. A review that returns forty undifferentiated comments has failed, because the author cannot tell what stops delivery from what is a preference.

| Review | Cannot proceed without | Primary evidence | Most common blocking trigger |
|---|---|---|---|
| General diagram | A reviewer who did not draw it | Versioned model and caption | Unlabelled dependency hiding risk |
| Business architecture | Capability or value-stream owner | Capability and obligation records | Obligation with no named control |
| Application | A consuming-team engineer | Container view, decision records | Two applications claiming one authority |
| Data | Data owner and privacy officer | Catalogue, lineage, retention schedule | Customer data store with no owner or retention |
| Integration | Producing and consuming owners | Contracts and delivery tests | State-changing operation with no idempotency |
| Security | Security architect and identity owner | Threat model, control-evidence map | Trust granted by network location |
| Infrastructure | Platform engineer, resilience owner | Placement, capacity, restore evidence | Backup never restored |
| Operational | Service owner and on-call engineer | Objectives, alerts, runbooks, dependencies | Alert with no named action |
| Migration | Cutover authority, data owner, operations | Transition view, wave plan, reconciliation | Mandatory control weakened for coexistence |

## Key takeaways

- An item belongs on a checklist only if the answer sits in an artefact; if it needs a debate, it is a discussion topic.
- Severity belongs to the item by default and to the decision authority by exception, which stops seniority setting priority.
- Blocking is a property of consequence: unsafe outcome, missing mandatory evidence, remediation after go-live, or an invalidated decision.
- Forty flat comments is a failed review; synthesise them into three or four risk themes and hand the rest over separately.
- Recording a deliberate non-risk is worth the ink: it stops the next reviewer paying again for settled work.
- The lifecycle map matters more than the item list, because a late security review finds correct findings nobody can afford to fix.
- Ownership questions outrank technology questions during migration, because ambiguous data authority causes harm no rollback undoes.
- These lists are a floor. Add your own items, and mark which are recommendations rather than requirements.

## Practical exercise

Take the Online Store checkout and its Notification Worker, which sends order confirmations by email. Product wants a refund flow that calls the external Payment Provider and notifies the customer.

Run the application, integration and data checklists against it. Produce at most eight findings, each recording the item it came from, the severity, why it is or is not blocking, and what closure evidence you would accept. Then synthesise them into no more than two risk themes, each naming the business driver it threatens.

A strong answer notices at least these. The refund has a lifecycle, so a state model is required and every state needs an exit. The refund call is state-changing, so the idempotency key and scope must be named; a duplicated refund is money out of the door, which makes it **S1**. Authoritative refund state must sit in one place, and the review must say which source an agent believes when the Order Database and the provider disagree. A weak answer lists twelve comments of equal weight, none naming closure evidence.

## Review checklist

This last list covers running the review itself, not any one domain.

- [ ] The decision the review supports is written down before the meeting, not discovered in it.
- [ ] The lifecycle stage is stated, and any overdue review is itself a finding.
- [ ] Each attendee owns a checklist and has seen the artefacts in advance.
- [ ] The severity scale and the blocking test were agreed before findings were raised.
- [ ] Each finding names an artefact, a severity, an owner and the evidence that would close it.
- [ ] Non-risks a reviewer checked are recorded, not silently dropped.
- [ ] Findings are grouped into themes before the outcome is decided.
- [ ] The outcome, the decision authority and the scope and version reviewed are recorded together.
- [ ] Author recommendations are distinguished from external requirements.
- [ ] Every condition has a closure date and evidenced closure.

## References and further reading

- [ISO-42010] ISO/IEC/IEEE, *Architecture description*, 42010:2022. Supports the diagram items on concerns, viewpoints and abstraction level. Normative for vocabulary.
- [SEI-ATAM-2000] Kazman, Klein and Clements, *ATAM: Method for Architecture Evaluation*, CMU/SEI-2000-TR-004, 2000. Supports risks, non-risks, sensitivity points, tradeoff points and risk themes. Informative.
- [NIST-CSF-2.0] NIST, *Cybersecurity Framework 2.0*, 2024. Supports control-to-evidence expectations across its six functions, including Govern. Informative.
- [NIST-SP-800-53R5] NIST, *Security and Privacy Controls for Information Systems and Organizations*, Rev. 5, 2020. Supports control-family framing and the contingency basis for recovery targets. Normative for US federal systems.
- [NIST-SP-800-207] NIST, *Zero Trust Architecture*, 2020. Supports the no-implicit-trust item and separating policy decision from policy enforcement. Informative.
- [NIST-SP-800-61R3] NIST, *Incident Response Recommendations and Considerations*, Rev. 3, 2025. Supports the incident severity and escalation item. Informative.
- [NIST-SP-800-34R1] NIST, *Contingency Planning Guide*, Rev. 1, 2010. Supports the tested-restore item. Informative.
- [NIST-PRIVACY-FRAMEWORK-1.0] NIST, *Privacy Framework*, 2020. Supports naming a lawful basis per personal-data flow. Informative.
- [NIST-DIGITAL-IDENTITY-800-63-4] NIST, *Digital Identity Guidelines*, Rev. 4. Supports naming credential type and lifecycle. Informative.
- [OWASP-ASVS-5.0.0] OWASP Foundation, *Application Security Verification Standard*, 2025. Supports declared verification levels; its chapters include authentication, access control, data protection and security logging. Normative when adopted.
- [OWASP-THREAT-MODELLING-2026] OWASP Foundation, *Threat Modelling Cheat Sheet*. Supports the four threat-modelling questions. Informative.
- [PCI-DSS-4.0.1] PCI Security Standards Council, *Data Security Standard*, 2024. Supports excluding full card numbers from telemetry. Normative in cardholder-data environments.
- [DAMA-DMBOK2-2017] DAMA International, *DAMA-DMBOK*, 2nd edition, 2017. Supports the ownership, classification, quality and lifecycle framing. Informative.
- [BCBS-239] Basel Committee, *Principles for effective risk data aggregation and risk reporting*, 2013. Supports assessing accuracy, completeness and timeliness separately, plus lineage and reconciliation. Supervisory principles.
- [BCBS-OPERATIONAL-RESILIENCE-2021] Basel Committee, *Principles for operational resilience*, 2021. Supports dependency mapping and approved degraded modes; its seven principles span governance, operational risk management, continuity testing, mapping interdependencies, third parties, incidents and resilient technology. Supervisory principles.
- [BCBS-OP-RISK-2021] Basel Committee, *Revisions to the Principles for the Sound Management of Operational Risk*, 2021. Supports linking change and incident records to the service inventory. Supervisory principles.
- [GOOGLE-SRE-SLO] Google, *Site Reliability Engineering: Service Level Objectives*, 2016. Supports named indicators, objectives and owners. Informative.
- [OPENTELEMETRY-DOCS-2026] OpenTelemetry documentation. Supports telemetry correlation. Informative.
- [AWS-WA-RELIABILITY-2026] AWS, *Well-Architected Framework, Reliability Pillar*. Supports placement and shared failure domains. Vendor guidance, informative.
- [KUBERNETES-DOCS-2026] Kubernetes documentation. Supports controllers, replicas, budgets and probes. Informative.
- [OPENAPI-3.1.1] OpenAPI Initiative, *OpenAPI Specification*, 2024. Supports the versioned-contract item. Normative for the format.
- [ASYNCAPI-3.1.0] AsyncAPI Initiative, *AsyncAPI Specification*, 2026. Supports the same item for message-driven interfaces. Normative for the format.
- [CNCF-CLOUDEVENTS-1.0.2] CloudEvents project, *CloudEvents Specification*, 2022. Supports event metadata and versioning. Normative for the envelope.
- [NYGARD-ADR-2011] Michael Nygard, *Documenting Architecture Decisions*, 2011. Supports the decision-record item. Informative.
- [C4-OFFICIAL] C4 model documentation. Supports declared notation and the meaning of a container. Informative.
- [BIAN-SERVICE-LANDSCAPE-14] BIAN, *Service Landscape*, 2026. Supports version discipline and Service Domains as semantic reference boundaries. Reference model, not a mandate.
- [W3C-WCAG-2.2] W3C, *Web Content Accessibility Guidelines*, 2023. Supports the contrast threshold and not relying on colour alone. Normative for web content; applied to figures by author recommendation.
