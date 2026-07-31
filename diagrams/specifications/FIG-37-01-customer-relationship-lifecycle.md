# FIG-37-01: Customer relationship lifecycle

## Purpose

Show how a prospect becomes, or does not become, a governed Horizon Bank customer relationship and how later change can trigger servicing or renewed due diligence.

## Audience

Business analysts, onboarding and financial-crime operations, customer-service owners and architects.

## Question answered

How does a prospect become and remain a governed customer relationship?

## Notation

Camunda-compatible Business Process Model and Notation (BPMN) 2.0 collaboration. Editable source: `diagrams/source/bpmn/FIG-37-01-customer-relationship-lifecycle.bpmn`. Publication export: `diagrams/exported/svg/FIG-37-01-customer-relationship-lifecycle.svg`.

## Required elements

- Scenario `HB-SCN-01 Establish Retail Customer Relationship`, value stream `HB-VS-01 Establish and Manage Relationship` and process `HB-PROC-01 Acquire and Manage Customers`.
- Separate `Prospect` pool and `Horizon Bank` pool. The bank pool has lanes `Channel and sales`, `Onboarding`, `Party and due diligence`, `Authorised review`, and `Customer servicing`.
- Catching message start event `Relationship application submitted`; none end events `Relationship established`, `Refusal recorded`, `Application withdrawn or expired`, and `Establishment failed with owned repair`.
- Tasks: capture application and consent; resolve existing party; collect and verify evidence; send `Request additional evidence`; screen and assess; review duplicate or potential match; decide relationship outcome; establish or link party; service task `Establish customer relationship`; provision access; retain evidence; schedule review; assess later material change; retain failed-establishment case for repair.
- Exclusive gateways: `Application complete?` with `complete` and `incomplete` branches; `Possible duplicate?` with `no match` and `review required` branches; `Screening or due-diligence referral?` with `clear` and `referral required` branches; `Relationship decision?` with `establish`, `restrict or defer`, and `refuse` branches; `Later material change requires reassessment?` with `no` and `yes` branches. Each gateway is data-based and every outgoing sequence flow is labelled.
- Event-based gateway `Await requested evidence` follows the send task `Request additional evidence`. Its outgoing flows may lead only to catching intermediate message events `Additional evidence received` and `Application withdrawn`, or to catching intermediate timer event `Evidence-response period expired`; the timer duration remains governed outside the figure.
- Interrupting error boundary event `Relationship establishment error` is attached to service task `Establish customer relationship`. It routes to `Retain failed-establishment case for repair` and then to end event `Establishment failed with owned repair`.
- Controlled responsibilities: `HB-APP-016 Customer Onboarding Orchestrator`, `HB-APP-015 Party Master and Customer Information`, `HB-APP-017 Know Your Customer Case Management`, `HB-APP-018 Name and Sanctions Screening`, `HB-APP-008 Customer Identity and Access Management`, `HB-APP-070 Enterprise Document and Content Management`, and `HB-APP-019 Customer Service Management`.
- Controls `HB-CTRL-01 Customer Due-Diligence Review` and `HB-CTRL-05 Party Identity Resolution and Duplicate Review`; reconciliation `HB-REC-001 Party Identity and Due-Diligence Alignment`.

## Required relationships

Sequence flows stay within the Horizon Bank pool. Message flows connect the prospect to application, evidence request, decision and access-notification touchpoints. `HB-APP-016` coordinates but does not own party identity or screening disposition. Establishment uses `HB-INT-020 Onboarded Party Establishment` to `HB-APP-015`. Referral assigns an authorised reviewer and returns a disposition to onboarding. Retained evidence links to the decision; it does not become a second party authority.

## Main flow or structure

Read left to right from application through identity resolution, due diligence, decision, party and relationship establishment, access provisioning, evidence retention and ongoing review. Use collapsed subprocesses only where needed to keep the main lifecycle readable.

## Alternative and exception flows

Show incomplete evidence through the specified event-based gateway and catching events, possible duplicate review, screening referral, restricted or deferred decision, refusal with retained rationale, the interrupting establishment-error boundary path, and a later material change returning to due-diligence assessment. Do not define jurisdiction-specific evidence, thresholds or timer durations.

## Scope

Scope is relationship establishment and ongoing governance for one illustrative retail prospect in a Horizon Bank country entity.

## Exclusions

Exclude product-account opening, detailed Decision Model and Notation logic, authentication-factor design, physical deployment, quantitative service targets and exact BIAN Service Domain mappings.

## Accessibility requirements

Pool and lane names must be text labels. Events, tasks and gateways must remain distinguishable in greyscale by standard BPMN shapes. Label every conditional branch and message flow. Use solid red labelled sequence flows or solid red labelled borders for refusal, expiry or failed-establishment paths. Minimum text size after placement is 12 pt on the spread.

## Source references

[OMG-BPMN], [FATF-RECOMMENDATIONS-2025], [BIAN-SERVICE-LANDSCAPE-14], plus the governed Horizon Bank catalogues named above.

## Chapter placement and caption

Place immediately after the final paragraph under `## Model the process and decisions separately` and before `## Application responsibilities`.

Publication caption: `Figure FIG-37-01. Customer relationship lifecycle. It shows how Horizon Bank coordinates application, identity resolution, due diligence, authorised review, relationship establishment and later reassessment; country-specific evidence and timing rules remain outside the figure.`

## Publication target

Two-page spread, 9.0 by 7.0 inches.

## Review criteria

- Exactly two pools and five named bank lanes are visible.
- All four end outcomes and both controls are labelled.
- No sequence flow crosses a pool boundary and every inter-pool exchange is a message flow.
- The normal path is traceable without crossing more than two connectors at any point.
- No text is clipped or smaller than 12 pt after placement on the two-page spread.
- The figure contains no invented jurisdiction rule, BIAN equivalence or numerical deadline.
