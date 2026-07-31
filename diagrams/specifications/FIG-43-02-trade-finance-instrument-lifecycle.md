# FIG-43-02: Trade-finance instrument lifecycle

## Purpose

Show how a trade-finance instrument moves from an authorised request through issuance, external exchange, document handling, exposure, claim or settlement and closure.

## Audience

Trade-finance product and operations teams, credit, payments, finance, legal and architecture stakeholders.

## Question answered

How does an instrument move from application through issuance, document handling, exposure and closure?

## Notation

Camunda-compatible BPMN 2.0 collaboration. Editable source: `diagrams/source/bpmn/FIG-43-02-trade-finance-instrument-lifecycle.bpmn`. Publication export: `diagrams/exported/svg/FIG-43-02-trade-finance-instrument-lifecycle.svg`.

## Required elements

- Scenario `HB-SCN-03 Issue and Settle Trade Instrument`, product `HB-PRD-09 Trade Finance`, value stream `HB-VS-10 Provide and Manage Trade Finance`, process `HB-PROC-06 Originate and Service Trade Finance`.
- Pools `Corporate customer`, `Horizon Bank`, `HB-EXT-016 Trade Finance Messaging Network`, and `External bank (ungoverned participant)`. The external bank is a separate contextual participant and is not part of the `HB-EXT-016` record name.
- Horizon Bank lanes `Channel and mandate`, `Trade-finance origination`, `Document examination and decision`, `Credit and exposure`, and `Payment, finance and closure`.
- Catching message start event `Authorised instrument request received`; none end events `Instrument closed with obligations resolved`, `Request refused or withdrawn`, and `Open exception retained`.
- Tasks: verify customer and mandate; capture supported instrument request; check product and limit; obtain decision from the accountable trade-finance role; issue instrument; send `Exchange trade-finance network message`; record contingent exposure; examine presentation or claim documents; record discrepancies; obtain authorised disposition; amend, honour or refuse; collapsed subprocess `Execute related payment`; record fee or settlement consequence; reconcile; close instrument and evidence.
- Exclusive gateways: `Instrument supported?` with `yes` and `no`; `Mandate and limit outcome?` with `clear`, `refer`, and `refuse`; `Issuance authorised by accountable trade-finance role?` with `yes` and `no`; `Document discrepancy found?` with `yes` and `no`; `Discrepancy disposition?` with `waive`, `request correction`, and `refuse`; `Payment required?` with `yes` and `no`; and `Closure conditions resolved?` with `yes` and `no`. Each is data-based and every outgoing sequence flow is labelled.
- Event-based gateway `Await external exchange response` follows `Exchange trade-finance network message` and leads only to catching intermediate message events `External response received` and `External rejection received`, or catching intermediate timer event `External-response period elapsed`. Event-based gateway `Await next instrument event` follows issuance and leads only to catching intermediate message events `Amendment requested` and `Presentation or claim received`, or catching intermediate timer event `Governed instrument expiry reached`. Timer durations and legal effects remain outside the figure.
- Interrupting error boundary event `Network exchange failed` is attached to `Exchange trade-finance network message`. Interrupting error boundary event `Related payment failed` is attached to `Execute related payment`. Both route to explicit investigation or the `Open exception retained` end outcome; neither silently closes the instrument.
- Applications `HB-APP-006 Corporate Digital Banking`, `HB-APP-010 Customer Entitlement and Mandate Service`, `HB-APP-048 Trade Finance Processing`, `HB-APP-030 Credit Exposure Aggregation`, `HB-APP-070 Enterprise Document and Content Management`, `HB-APP-033 Payment Initiation Service`, `HB-APP-036 Settlement and Nostro Management`, `HB-APP-058 Product Subledger Platform`; interfaces `HB-INT-047 Trade Finance Service`, `HB-INT-048 Trade Contingent Exposure Event`, `HB-INT-073 Trade Finance Network Message`; controls `HB-CTRL-04 Trade Document and Discrepancy Review`, `HB-CTRL-21 Trade Instrument Authority and Limit Control`; reconciliations `HB-REC-021 Trade-Finance Contingent Obligation`, `HB-REC-022 Trade-Finance Documents, Fees and Cash`; events `HB-ACC-04 Trade Contingent Obligation Recognised`, `HB-ACC-20 Trade Finance Fee Charged`, `HB-ACC-21 Trade Finance Claim or Settlement Paid`.

## Required relationships

Message flows connect the customer, `HB-EXT-016 Trade Finance Messaging Network`, and ungoverned external-bank pools to the Horizon Bank pool; sequence flows never cross pool boundaries. `HB-APP-048` remains instrument authority. `HB-INT-073 Trade Finance Network Message` crosses the `HB-EXT-016` boundary, while any onward external-bank exchange remains contextual and does not create a governed Horizon Bank interface. `HB-INT-048` publishes lifecycle exposure changes to `HB-APP-030`; payment execution remains in the payments domain. Closure occurs only after exposure, documents, fees, cash, claims and exceptions are resolved. A network message does not prove acceptance, settlement or legal effect.

## Main flow or structure

Read left to right across origination and issuance, then a separate event-triggered presentation or claim phase, followed by disposition, settlement and closure. Use a collapsed payment subprocess and a visible exposure update at issuance, amendment, claim and closure.

## Alternative and exception flows

Show unsupported instrument, mandate or limit failure, referral, amendment, external rejection or no response through the specified catching events, missing or discrepant documents, authorised waiver or refusal, claim dispute, the attached network or payment error paths, unresolved contingent exposure, fee or cash reconciliation break and governed expiry. Do not specify UCP 600 incorporation, timer durations, documentary deadlines or country law.

## Scope

Scope is a generic Horizon Bank instrument lifecycle with letter of credit, guarantee, documentary collection or trade loan variants left to governed product design.

## Exclusions

Exclude legal interpretation, tax, document standard, goods or vessel screening, network membership, exact time limits, journal rules, physical deployment and exact BIAN mappings.

## Accessibility requirements

Standard BPMN shapes and named pools or lanes carry meaning in greyscale. Every gateway branch and message flow is labelled. Both external pools use dashed contextual boundaries, and the external-bank pool includes the text `ungoverned participant`. Refused or unresolved outcomes use solid red labelled sequence flows or solid red labelled borders. Minimum text size after placement is 12 pt on the spread.

## Source references

[OMG-BPMN], [ICC-UCP600-GUIDANCE-2023], [CPMI-CORRESPONDENT-BANKING-2016], [BIAN-SERVICE-LANDSCAPE-14], Horizon Bank trade-finance catalogues.

## Chapter placement and caption

Place immediately after the two Level 2 process bullets under `## Trade finance is a complete instrument lifecycle` and before the paragraph beginning `The capability model is equally explicit.`

Publication caption: `Figure FIG-43-02. Trade-finance instrument lifecycle. It shows authorised request, issuance, external exchange, document decision, contingent exposure, payment consequence and controlled closure without prescribing instrument-specific law or deadlines.`

## Publication target

Two-page spread, 9.0 by 7.0 inches.

## Review criteria

- Exactly four pools and five Horizon Bank lanes are shown; `HB-EXT-016 Trade Finance Messaging Network` and `External bank (ungoverned participant)` remain separate.
- All three end outcomes, all three interfaces, two controls, two reconciliations and three accounting events are labelled.
- Exposure is updated at least at issuance and closure, and closure cannot bypass unresolved exposure.
- At least nine alternative or exception paths are visible.
- All seven exclusive gateways, both event-based gateways, their six catching events and both attached error boundary events use the specified BPMN types; no unlisted decision gateway is introduced.
- No sequence flow crosses pools and no network message is labelled as settlement proof.
- No text is below 12 pt after placement on the spread and no jurisdiction rule or deadline is invented.
