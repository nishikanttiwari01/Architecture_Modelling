# FIG-51-02: Payment contract and event sequence

## Purpose

Show how synchronous decisions, durable command acceptance, asynchronous processing, external messages, events and observable outcomes combine in one cross-border payment.

## Audience

Integration architects, payment developers, testers, operations teams, data owners and control owners.

## Question answered

How do synchronous acceptance, asynchronous processing and observable outcomes combine safely without confusing receipt, acceptance, clearing and settlement?

## Notation

PlantUML sequence diagram using `diagrams/styles/part-v-plantuml-style.puml`.

- Editable source: `diagrams/source/plantuml/FIG-51-02-payment-contract-event-sequence.puml`
- Publication export: `diagrams/exported/svg/FIG-51-02-payment-contract-event-sequence.svg`

## Required elements

`Customer channel`; `HB-APP-033 Payment Initiation Service`; `HB-APP-010 Customer Entitlement and Mandate Service`; `HB-APP-018 Name and Sanctions Screening`; `HB-APP-034 Payment Orchestration`; `HB-APP-035 Payment Routing and Clearing`; `HB-APP-038 Correspondent Banking Management`; `HB-APP-036 Settlement and Nostro Management`; `HB-APP-056 Funding and Liquidity Management`; `HB-APP-037 Payment Investigations and Exceptions`; `External networks HB-EXT-004 / HB-EXT-005`.

## Required relationships

1. Channel -> `HB-APP-033`: payment initiation through the applicable governed initiation API.
2. `HB-APP-010` -> `HB-APP-034`: `HB-INT-015 Payment Entitlement Decision`, producer-to-consumer. A note may show that orchestration requests the provided API, but the governed direction must remain explicit.
3. `HB-APP-018` -> `HB-APP-034`: `HB-INT-026 Transaction Sanctions Screening`, producer-to-consumer.
4. `HB-APP-033` -> `HB-APP-034`: `HB-INT-036 Accepted Payment Command` with payment reference and idempotency key.
5. `HB-APP-034` --> `HB-APP-033`: `Business acceptance or rejection`, not settlement.
6. `HB-APP-034` -> `HB-APP-035`: `HB-INT-037 Payment Clearing Instruction`.
7. `HB-APP-035` -> `HB-APP-038` through `HB-EXT-004`: `HB-INT-105 Cross-Border Financial Message`.
8. `HB-APP-038` -> `HB-APP-036` through `HB-EXT-005`: `HB-INT-065 Correspondent Settlement Instruction`.
9. `HB-APP-036` --> `HB-APP-056`: `HB-INT-066 Intraday Settlement Position Event`.
10. `HB-APP-034` --> channel: later `Processing, rejected, returned, investigation or settled status` using a clearly labelled conceptual status path; do not invent an `HB-INT` ID.

## Main flow or structure

Use `alt` fragments for `Entitlement denied`, `Screening referral`, `Command duplicate`, `Clearing or correspondent timeout`, `Returned or investigation required`, and `Settlement outcome known`. Entitlement denial ends before `HB-INT-036`. Duplicate command returns the prior acceptance result under `HB-CTRL-15 Payment Duplicate and Idempotency Control`. Timeout or unknown outcome routes to `HB-APP-037` and requires `HB-REC-012 Payment Instruction to Processing Status`, `HB-REC-014 Settlement Account and Payment Ledger` and `HB-REC-015 Correspondent Cash and Nostro` before replay or closure.

## Alternative and exception flows

`Entitlement denied` returns a business rejection from `HB-APP-034` to `HB-APP-033` and terminates before `HB-INT-036`. `Screening referral` routes the case to the applicable investigation path and terminates as `Payment held for review`, not accepted. `Command duplicate` applies `HB-CTRL-15` and returns the prior acceptance result without creating a second clearing instruction. `Clearing or correspondent timeout` routes the unknown outcome to `HB-APP-037`; replay is blocked until `HB-REC-012`, `HB-REC-014` and `HB-REC-015` establish the processing, ledger and nostro positions. `Returned or investigation required` terminates as `Returned` or `Investigation open`; `Settlement outcome known` emits `HB-INT-066` and permits later conceptual status `Settled`. None of these paths relabels receipt or business acceptance as settlement.

## Scope

Scope is logical interaction behaviour for `HB-SCN-02 Execute Cross-Border Payment`.

## Exclusions

Exclude physical protocol, endpoint, queue product, country rail, finality rule, service-level target and customer wording. Do not represent a transport acknowledgement, HTTP response or message receipt as settlement.

## Accessibility requirements

Number messages 1 to 10. Solid arrows indicate synchronous calls or directed exchanges; dashed arrows indicate asynchronous facts or later status, with a legend. Every `alt` condition and outcome is text-labelled. Text meets 14 pt and 12 pt minima.

## Source references

- `[OPENAPI-3.2-PV51]`
- `[EVENT-CONTRACTS-PV51]`
- `examples/horizon-bank/scenario-catalogue.md`
- `examples/horizon-bank/interfaces.md`
- `examples/horizon-bank/controls.md`
- `examples/horizon-bank/reconciliations.md`

## Chapter placement and publication caption

Place immediately after the numbered trace in `## Worked interaction trace: cross-border payment`, before `## Choosing the style`.

`Figure FIG-51-02. Payment contract and event sequence. Synchronous entitlement and screening decisions precede a durable accepted-payment command, while clearing, correspondent exchange, settlement-position events and later status remain separate observable outcomes with explicit repair paths.`

## Page target

Two-page landscape spread, maximum live area 10.0 by 7.0 inches, with no critical content in the central 0.5-inch gutter band.

## Review criteria

- All eleven lifelines, ten numbered interactions and six alternative fragments appear.
- `HB-INT-015`, `HB-INT-026`, `HB-INT-036`, `HB-INT-037`, `HB-INT-105`, `HB-INT-065` and `HB-INT-066` match catalogue directions.
- Entitlement denial cannot reach `HB-INT-036`; command acceptance is never labelled settled.
- Unknown outcomes route to `HB-APP-037` and all three reconciliations before replay or closure.
- The unregistered later-status path is explicitly conceptual and has no invented ID.
- No clipping or overlap; message labels and arrowheads remain readable across the spread and outside the gutter.
