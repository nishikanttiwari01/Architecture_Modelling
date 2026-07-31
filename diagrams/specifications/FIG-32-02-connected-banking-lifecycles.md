# FIG-32-02: Connected banking lifecycles

## Purpose

Show that customer, product, agreement, transaction, position, case, accounting and reporting lifecycles progress concurrently and affect one another.

## Audience

Banking beginners, business analysts, architects, product owners and finance or operations practitioners.

## Question answered

How do customer, product, transaction, risk, accounting and reporting lifecycles interact?

## Notation

- Notation: original PlantUML conceptual lifecycle view.
- Editable source: `diagrams/source/plantuml/FIG-32-02-connected-banking-lifecycles.puml`.
- Publication export: `diagrams/exported/svg/FIG-32-02-connected-banking-lifecycles.svg`.
- Layout target: single page, maximum live area 4.5 inches wide by 7.0 inches high.

## Required elements

Use eight lifecycle bands labelled `Party and customer`, `Product`, `Agreement`, `Transaction`, `Position and risk`, `Case or exception`, `Accounting` and `Reporting`. These labels describe lifecycle viewpoints, not catalogue records.

Use the ten governed value streams as traceability anchors:

- `HB-VS-01 Establish and Manage Relationship`.
- `HB-VS-02 Design and Manage Product`.
- `HB-VS-03 Acquire and Service Deposit or Account`.
- `HB-VS-04 Execute and Settle Transaction`.
- `HB-VS-05 Provide and Manage Credit`.
- `HB-VS-06 Safeguard and Service Assets`.
- `HB-VS-07 Manage Financial Position`.
- `HB-VS-08 Resolve Exception`.
- `HB-VS-09 Record, Reconcile and Report`.
- `HB-VS-10 Provide and Manage Trade Finance`.

## Required relationships

- `HB-VS-01` anchors the party/customer lifecycle and `enables governed participation in` agreement lifecycles.
- `HB-VS-02` anchors product definition and `sets governed terms for` agreement lifecycles.
- `HB-VS-03`, `HB-VS-05`, `HB-VS-06` and `HB-VS-10` anchor distinct agreement lifecycles; do not collapse deposit, credit, asset-service and trade-finance agreements.
- `HB-VS-04` anchors transaction processing and `changes` agreement status, balances or positions when applicable.
- Transaction and market events `change and are constrained by` the position-and-risk lifecycle anchored by `HB-VS-07`. Use two directed connectors, not one unqualified bidirectional arrow.
- A rejection, alert, complaint or failure `opens` the case lifecycle through `HB-VS-08`; authorised repair `returns a governed outcome to` the originating lifecycle.
- Recognised business events `produce accounting consequences for` `HB-VS-09`; reconciled accounting and governed source data `support` reporting.
- Reporting decisions or detected breaks `trigger correction or review in` the relevant source lifecycle without overwriting its history.

## Main flow or structure

Use stacked horizontal lifecycle bands with one dominant left-to-right time direction. Place the value-stream IDs at the lifecycle bands they anchor. Use a small number of vertical connectors only at the meaningful intersections listed above. A legend must state that the value streams trace into lifecycles but are not lifecycle states.

## Alternative and exception flows

Show a case loop for rejection or repair and a late-adjustment loop from accounting/reporting to the governed source lifecycle. Show a continuing relationship or product lifecycle beyond the completion of one transaction.

## Scope

Conceptual whole-bank lifecycle interaction, using Horizon Bank value streams as anchors.

## Exclusions

- Detailed state names, BPMN tasks, application interactions, journal entries or report definitions.
- A claim that all lifecycles start or finish together.
- Jurisdiction-specific legal or accounting rules.

## Accessibility requirements

Each band carries a text lifecycle name and every cross-lifecycle connector has a verb. Use solid arrows for main effects and the exception border plus `Exception or repair` wording for the case loop. Minimum final sizes are 14 pt for lifecycle labels and 12 pt for connectors and legend. Accessibility text must list the eight lifecycles and describe each intersection.

## Source references

- `[BCBS-CORE-PRINCIPLES-2024-PV32]`
- `[IFRS-CONCEPTUAL-FRAMEWORK-2018]`
- `examples/horizon-bank/value-streams.md`

## Chapter placement and publication caption

Place immediately after the lifecycle table in Chapter 32, section `Connected lifecycles explain the bank`, and before the paragraph beginning `The intersections matter`.

Publication caption: `Figure FIG-32-02. Connected banking lifecycles. It shows how customer, product, agreement, transaction, position, exception, accounting and reporting lifecycles intersect without implying that they share one start, state model or owner.`

## Review criteria

- All eight lifecycle labels and all ten value-stream IDs and names are present and exact.
- Deposit/account, credit, asset-service and trade-finance agreement lifecycles remain distinct.
- The case loop and late-adjustment loop are explicit and do not imply history is overwritten.
- At 4.5 inches wide, all labels remain at least 12 pt, no label overlaps a connector, no arrow direction is ambiguous, and there are no more than four vertical cross-band connectors in any one horizontal third of the figure.
