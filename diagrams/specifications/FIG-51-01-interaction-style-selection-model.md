# FIG-51-01: Interaction-style selection model

## Purpose

Help architects select among API, command, event, general message, batch, file, workflow and external-network exchange from business meaning, completion, timing and failure needs.

## Audience

Integration and solution architects, developers, data and security practitioners, testers and operations teams.

## Question answered

When should an architect use an API, command, event, message, batch, file, workflow or external-network exchange?

## Notation

PlantUML decision model using `diagrams/styles/part-v-plantuml-style.puml`.

- Editable source: `diagrams/source/plantuml/FIG-51-01-interaction-style-selection-model.puml`
- Publication export: `diagrams/exported/svg/FIG-51-01-interaction-style-selection-model.svg`

## Required elements

- `Does the caller need an immediate bounded decision or enquiry?` -> `API`, example `HB-INT-015 Payment Entitlement Decision`.
- `Is one logical owner being asked to perform an action?` -> `Command`, example `HB-INT-036 Accepted Payment Command`.
- `Has an authoritative fact already occurred?` -> `Event`, example `HB-INT-066 Intraday Settlement Position Event`.
- `Is the exchange a bilateral or mixed asynchronous protocol?` -> `Message`, example `HB-INT-105 Cross-Border Financial Message`.
- `Is work naturally scheduled or grouped as a controlled population?` -> `Batch`, example `HB-INT-082 Subledger Journal Batch`.
- `Is a governed bulk document or external submission required?` -> `File`, example `HB-INT-088 Regulatory Return Submission`.
- `Is a human assignment, evidence-bearing case hand-off or variable path required?` -> `Workflow`, example `HB-INT-067 Correspondent Investigation Exchange`.
- `Does the exchange cross an independently governed network?` -> add an `External network boundary`, not a replacement interaction style.

Every outcome must carry a `Check` note: authority and business completion; identity and access; classification; time and cut-off; idempotency and duplicates; correlation; versioning; failure, owner and reconciliation.

## Required relationships

Use a question-first top-to-bottom flow. `API` may lead to `durable acceptance plus later event/status` where immediate protocol response is not business completion. A command can be transported synchronously or asynchronously; an event and message can use the same platform; batch and file are not synonyms. The external-network decision wraps the chosen exchange with identity, calendar, finality, support and contingency concerns.

## Main flow or structure

Start at `Define trigger, expected outcome, producer, consumer and authority`, then test `Does the caller need an immediate bounded decision or enquiry?`; `Yes` selects `API` and `No` continues to `Is one logical owner being asked to perform an action?`. Continue the `No` path through `Has an authoritative fact already occurred?`, `Is the exchange a bilateral or mixed asynchronous protocol?`, `Is work naturally scheduled or grouped as a controlled population?`, `Is a governed bulk document or external submission required?`, and `Is a human assignment, evidence-bearing case hand-off or variable path required?`, selecting `Command`, `Event`, `Message`, `Batch`, `File`, or `Workflow` respectively. After a style is selected, test `Does the exchange cross an independently governed network?`; `Yes` wraps the selected style with `External network boundary`, while `No` proceeds directly to `Apply contract checks`. `API` also branches on `Is protocol response the business completion?`; `No` adds `Durable acceptance plus later event/status`. Every successful path terminates at `Interaction style and governed contract ready for review` after all eight checks are attached.

## Alternative and exception flows

Show `Meaning unclear` returning to define trigger, expected outcome, producer, consumer and authority. Show `Needs several semantics` leading to `Compose styles explicitly`, not `pick one technology`. Show `Cannot define duplicate or uncertain-outcome behaviour` leading to `Contract incomplete`.

## Scope

Scope is conceptual interaction-style selection.

## Exclusions

Exclude transport or vendor selection, endpoints, performance targets, schema detail, scheme membership and any claim that OpenAPI, AsyncAPI or CloudEvents establishes business ownership or resilience.

## Accessibility requirements

Each outcome uses its style name, definition and example ID. All branches are labelled. Shapes and text distinguish question, outcome, guardrail and exception independently of colour. Minimum text sizes are 14 pt and 12 pt.

## Source references

- `[OPENAPI-3.2-PV51]`
- `[EVENT-CONTRACTS-PV51]`
- `[BIAN-14-MAPPING-PV49-52]`
- `examples/horizon-bank/interfaces.md`
- `examples/horizon-bank/external-networks.md`

## Chapter placement and publication caption

Place after the interaction-style table in `## Interaction style is a design decision`, before `## A minimum governed contract`.

`Figure FIG-51-01. Question-first interaction-style selection model. The business meaning and completion rule select API, command, event, message, batch, file or workflow; an external network adds a trust and operating boundary rather than replacing the exchange style.`

## Page target

Single-page portrait, maximum live area 4.5 by 7.0 inches.

## Review criteria

- All seven interaction outcomes, eight contract checks and external-network boundary appear.
- Each outcome includes the exact example ID and name.
- `API` does not imply business completion, and `Event` is reachable only after an authoritative fact.
- All decision branches are labelled and `Meaning unclear` loops to contract definition.
- No numerical timing, retry or capacity value is invented.
- No clipping, overlap or ambiguous connector direction; at most five crossings.
