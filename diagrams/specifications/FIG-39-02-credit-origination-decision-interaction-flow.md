# FIG-39-02: Credit-origination decision and interaction flow

## Purpose

Show how an applicant, origination responsibility, credit decision, documentation, booking and disbursement collaborate while preserving exceptions and decision evidence.

## Audience

Credit, underwriting, operations, control and architecture stakeholders.

## Question answered

How do application, underwriting, decision, documentation and booking collaborate?

## Notation

Camunda-compatible BPMN 2.0 collaboration. Editable source: `diagrams/source/bpmn/FIG-39-02-credit-origination-decision-interaction-flow.bpmn`. Publication export: `diagrams/exported/svg/FIG-39-02-credit-origination-decision-interaction-flow.svg`.

## Required elements

- `Applicant` pool, logical `Credit information service` pool representing `HB-EXT-013 Credit Information Connectivity`, and `Horizon Bank` pool.
- Horizon Bank lanes `Channel and origination`, `Credit assessment and decision`, `Documentation and fulfilment`, and `Loan and facility servicing`.
- Catching message start event `Credit application submitted`; none end events `Loan booked and disbursed`, `Application declined`, `Application withdrawn or offer expired`, and `Fulfilment failed with owned repair`.
- Tasks: capture and complete application; send `Request additional information`; service task `Obtain permitted external credit information`; assess affordability or business credit; evaluate fraud and policy; make authorised decision; record rationale and conditions; send `Issue offer`; complete documentation and conditions; service task `Book agreement and loan or facility`; service task `Release disbursement`; send accounting message and reconcile.
- Exclusive gateways: `Information complete?` with `yes` and `no`; `Credit decision outcome?` with `offer`, `conditional offer`, `refer`, and `decline`; `Exception or override authorised by accountable credit role?` with `yes` and `no`; and `Conditions satisfied?` with `yes` and `no`. Each is data-based and every outgoing sequence flow is labelled.
- Event-based gateway `Await additional information` follows `Request additional information` and leads only to catching intermediate message events `Additional information received` and `Application withdrawn`, or catching intermediate timer event `Information-response period expired`. Event-based gateway `Await offer response` follows `Issue offer` and leads only to catching intermediate message events `Offer accepted` and `Offer declined or application withdrawn`, or catching intermediate timer event `Offer expired`. Timer durations are governed outside the figure.
- Interrupting error boundary event `Credit-information service unavailable` is attached to `Obtain permitted external credit information`. Interrupting error boundary events `Booking rejected` and `Disbursement failed` are attached respectively to `Book agreement and loan or facility` and `Release disbursement`; both route to the owned-repair end outcome.
- Applications `HB-APP-023 Consumer Loan Origination`, `HB-APP-024 Mortgage Origination`, `HB-APP-025 Business and Corporate Credit Origination`, `HB-APP-026 Credit Decision Management`, `HB-APP-027 Loan and Facility Servicing`, `HB-APP-070 Enterprise Document and Content Management`, `HB-APP-072 Enterprise Business Rules Platform`; interfaces `HB-INT-029 Consumer Credit Decision`, `HB-INT-030 Secured and Corporate Credit Assessment`, `HB-INT-061 Credit Rule Decision`, `HB-INT-102 Credit Bureau Exchange`, `HB-INT-040 Loan Accounting Message`.

## Required relationships

Sequence flows remain within the bank. External credit exchange uses message flows. `HB-INT-029 Consumer Credit Decision` returns from `HB-APP-026` to `HB-APP-023`. `HB-INT-030 Secured and Corporate Credit Assessment` has `HB-APP-025` as its governed consumer; annotate the mortgage return route as a catalogue gap rather than drawing a confirmed `HB-APP-026` to `HB-APP-024` interface. `HB-INT-061` supplies deterministic rule results to credit decision management. Booking occurs only after accepted offer and satisfied conditions.

## Main flow or structure

Use a compact left-to-right primary flow based on `HB-SCN-06`, with a labelled corporate variation note for `HB-SCN-07`. Keep the human authorised decision visible even where a rule or model contributes.

## Alternative and exception flows

Show the specified additional-information wait and expiry, credit-information service failure, referral to an authorised underwriter, decline, conditional authorisation by the accountable credit role, policy exception or model override, the specified offer expiry or withdrawal events, failed documentation, the attached booking and disbursement error paths, and finance reconciliation break. No path may silently treat `Refer` as `Declined`.

## Scope

Scope is origination through initial booking and disbursement.

## Exclusions

Exclude detailed collateral valuation, covenant monitoring, collections, product-specific legal forms, score or affordability values, jurisdiction rules, accounting entries, deployment design and BIAN equivalence.

## Accessibility requirements

Use formal BPMN event, task, gateway and message-flow symbols with text labels. Decision outcomes and exception events use solid red labelled sequence flows or solid red labelled borders, not colour alone. The mortgage catalogue gap uses a neutral bordered note. Minimum text size after placement is 12 pt on the spread.

## Source references

[OMG-BPMN], [BCBS-CREDIT-RISK-PRINCIPLES-2025], [IFRS-9-2026], Horizon Bank scenario, application, interface, control and reconciliation catalogues.

## Chapter placement and caption

Place immediately after the twelve-stage list under `## Customer journey and origination process` and before the paragraph beginning `A Business Process Model and Notation (BPMN) model should show`.

Publication caption: `Figure FIG-39-02. Credit-origination decision and interaction flow. It separates information gathering, authorised decision, offer, documentation, booking and disbursement and keeps referral, expiry and failure paths visible.`

## Publication target

Two-page spread, 9.0 by 7.0 inches.

## Review criteria

- Exactly three pools and four Horizon Bank lanes are present.
- All four end outcomes and at least eight alternative or exception paths are shown.
- All four exclusive gateways, both event-based gateways, their six catching events and all three attached error boundary events use the specified BPMN types; no unlisted decision gateway is introduced.
- `HB-INT-029`, `HB-INT-030`, `HB-INT-061`, `HB-INT-102` and `HB-INT-040` use catalogue directions.
- The mortgage consumer gap is visible and no unregistered return interface is drawn.
- No sequence flow crosses pools, no text is clipped and no text is below 12 pt after placement on the spread.
- No jurisdiction rule, score value or BIAN equivalence is invented.
