# FIG-31-01: Part V navigation and traceability

## Purpose

Show how Part V traces one banking outcome through governed Horizon Bank business, information, application, control and operating records, while keeping the candidate BIAN reference assessment separate from bank-owned implementation decisions.

## Audience

Beginner architects, banking practitioners, application and data architects, and governance reviewers.

## Question answered

How does a banking outcome trace through BIAN reference concepts and bank-owned implementation?

## Notation

- Notation: original PlantUML conceptual traceability view.
- Editable source: `diagrams/source/plantuml/FIG-31-01-part-v-navigation-and-traceability.puml`.
- Publication export: `diagrams/exported/svg/FIG-31-01-part-v-navigation-and-traceability.svg`.
- Layout target: single page, maximum live area 4.5 inches wide by 7.0 inches high.

## Required elements

Use the exact payment-initiation records below.

- Illustrative stakeholder outcome, without a catalogue ID: `Access and move funds safely`.
- `HB-PRD-07 Payment and Cash Management`.
- `HB-VS-04 Execute and Settle Transaction`.
- `HB-DOM-051 Payment Initiation and Execution`.
- `HB-CAP-051 Payment Initiation`.
- `HB-PROC-120 Initiate, Validate and Route a Payment`.
- `HB-APP-002 Retail Mobile Banking`.
- `HB-APP-033 Payment Initiation Service`.
- `HB-APP-034 Payment Orchestration`.
- `HB-INT-023 Retail Payment Initiation`, `HB-INT-026 Transaction Sanctions Screening`, `HB-INT-027 Funds and Account Control` and `HB-INT-036 Accepted Payment Command`.
- `HB-DATA-08 Payments, Clearing and Settlement` and `HB-SOR-08 Payment Instruction and Processing Authority`.
- `HB-CTRL-14 Payment Instruction, Entitlement and Funds Validation` and `HB-CTRL-15 Payment Duplicate and Idempotency Control`.
- `HB-CRIT-02 Make a Time-Critical Payment`.
- `HB-BIAN-02 Payment Responsibility Candidate`, explicitly labelled `Unverified candidate`.
- A bank-owned decision point labelled `Software-service and deployment decisions: pending`, with no invented identifier.

## Required relationships

- The illustrative outcome is `offered through` `HB-PRD-07` and `progressed through` `HB-VS-04`.
- `HB-VS-04` is `organised locally through` `HB-DOM-051`, `supported by` `HB-CAP-051` and `performed through` `HB-PROC-120`. These links are traceability links, not equivalence.
- `HB-PROC-120` is `supported by` `HB-APP-002`, `HB-APP-033` and `HB-APP-034`.
- Show the four interfaces as labelled directed exchanges attached to the relevant application responsibilities. Do not replace them with an unlabelled `integrates with` line.
- The application path `uses governed information in` `HB-DATA-08`, with authority `qualified by` `HB-SOR-08`, and is `controlled by` `HB-CTRL-14` and `HB-CTRL-15`.
- The end-to-end outcome `contributes to` `HB-CRIT-02`.
- The local product, value-stream, domain, capability and process set is `assessed against` `HB-BIAN-02` with a dotted candidate-reference connector. `HB-BIAN-02` must not connect with `equals`, `implements` or `is`.
- `HB-APP-033` and `HB-APP-034` both connect to the pending software-service and deployment decision point using `may be realised by`. This visible branch demonstrates that physical boundaries are separate decisions.

## Main flow or structure

Use a left-to-right Horizon Bank trace from outcome to operation. Place BIAN reference material in a separate labelled container above or below the bank-owned chain. Place the pending physical-design decision in a third labelled container. Use dotted lines only for candidate reference and evidence relationships.

## Alternative and exception flows

Show the many-to-many implementation warning as a concise note beside `HB-BIAN-02`: one candidate responsibility can relate to several bank responsibilities and applications, and one application can support several candidate responsibilities. Do not invent additional BIAN candidates to illustrate the branch.

## Scope

One payment-initiation navigation thread that teaches the Part V traceability method.

## Exclusions

- Exact BIAN Service Domain or Service Operation names beyond the governed unverified candidate record.
- Clearing, settlement, accounting and reconciliation detail.
- Vendor products, deployable-service names, databases, teams or physical topology.
- BIAN conformance claims or one-to-one equivalence.

## Accessibility requirements

Use explicit role labels for `Horizon Bank-owned model`, `BIAN reference assessment` and `Physical design decision`. Every connector has a directional verb. Use the shared Part V palette, but retain container labels, line patterns and stereotypes as non-colour cues. Minimum final sizes are 14 pt for element labels and 12 pt for relationship labels and notes. Provide accessibility text that reads the complete trace in order and states that the BIAN candidate is unverified.

## Source references

- `[BIAN-SERVICE-LANDSCAPE-14]`
- `[BIAN-14-CORE-CONCEPTS-PV31]`
- `examples/horizon-bank/bian-mapping-register.md`
- The governed catalogue files containing the listed `HB-*` records.

## Chapter placement and publication caption

Place immediately after the table in Chapter 31, section `Worked traceability: payment initiation`, and before the paragraph beginning `The trace does not claim`.

Publication caption: `Figure FIG-31-01. Part V navigation and traceability. It follows one payment-initiation outcome through Horizon Bank's governed business, application, information, control and operating records, while keeping an unverified BIAN candidate and physical design decisions separate.`

## Review criteria

- All listed IDs and names match their governed catalogue records exactly.
- The BIAN and Horizon Bank containers are visually separate, and no connector implies equivalence.
- All four interface IDs are readable and their arrows follow the catalogue producer-to-consumer rule.
- The pending physical-design point is visible and carries no invented product, service or deployment value.
- At 4.5 inches wide, no text is below 12 pt, no text or arrowhead lies within 0.15 inches of the SVG boundary, and there is no clipping, overlap or more than two connector crossings.
- A reviewer can follow the primary trace and identify the candidate mapping, information authority, two controls and critical operation without consulting colour.
