# FIG-31-02: BIAN concepts and modelling boundaries

## Purpose

Distinguish the BIAN concepts used in Part V and show where the BIAN reference stops and Horizon Bank's bank-owned business and implementation model begins.

## Audience

Banking practitioners, beginner architects, business analysts and reviewers who need a reliable conceptual boundary before reading later BIAN mappings.

## Question answered

How do Service Domains, Business Scenarios, Service Operations and Control Records differ?

## Notation

- Notation: original PlantUML conceptual view, not a reproduction of a BIAN metamodel or Service Landscape diagram.
- Editable source: `diagrams/source/plantuml/FIG-31-02-bian-concepts-and-modelling-boundaries.puml`.
- Publication export: `diagrams/exported/svg/FIG-31-02-bian-concepts-and-modelling-boundaries.svg`.
- Layout target: single page, maximum live area 4.5 inches wide by 7.0 inches high.

## Required elements

In the `BIAN 14.0 reference` container, use the official concept names `Service Landscape`, `Business Area`, `Business Domain`, `Service Domain`, `Business Scenario`, `Service Operation`, `Control Record` and `Business Object Model`.

In the separate `Horizon Bank-owned model` container, use these exact examples:

- `HB-DOM-050 Payments`.
- `HB-CAP-050 Payment Management`.
- `HB-PROC-04 Execute and Settle Payments`.
- `HB-APP-034 Payment Orchestration`.
- `HB-DATA-08 Payments, Clearing and Settlement`.
- `HB-BIAN-02 Payment Responsibility Candidate`, labelled `Unverified candidate mapping record`.

Add a third container labelled `Separate physical design` containing the non-catalogue questions `Deployable service?`, `Application boundary?`, `Database boundary?` and `Team boundary?`. These are questions, not asserted records.

## Required relationships

- `Service Landscape` `provides navigation across` BIAN reference groupings and Service Domains.
- `Business Area` `groups` related BIAN reference content; `Business Domain` `groups` related `Service Domain` responsibilities.
- `Service Domain` `offers` `Service Operation`, `uses lifecycle information organised through` `Control Record`, and `participates in` `Business Scenario`.
- `Business Object Model` `informs semantic comparison for` Service Operations and Control Record information. Do not imply a physical schema.
- In the Horizon Bank container, `HB-DOM-050` `organises` `HB-CAP-050`; `HB-CAP-050` `supports` `HB-PROC-04`; `HB-PROC-04` is `supported by` `HB-APP-034` and `uses information in` `HB-DATA-08`.
- `HB-BIAN-02` `records a candidate assessment between` the local responsibility set and BIAN 14.0. Use a dotted line and place `exact BIAN objects pending verification` on the line.
- `HB-APP-034` `requires separate decisions about` the four physical-design questions.

## Main flow or structure

Use three clearly labelled vertical bands: BIAN reference concepts, Horizon Bank-owned records and separate physical design. Within the BIAN band, place `Service Domain` centrally and the other concepts around it according to their distinct questions. Keep the local payment example compact and subordinate to the concept comparison.

## Alternative and exception flows

Show a warning note: `A BIAN Business Scenario is not a complete Horizon Bank process, and a Control Record is not one database record.` No behavioural exception path is required.

## Scope

The minimum BIAN 14.0 concepts and modelling boundaries needed for Part V.

## Exclusions

- Exact current Service Domain or Service Operation names.
- The complete BIAN metamodel, Service Landscape or Business Object Model.
- Formal process sequence, API schemas, runtime topology or BIAN conformance.
- Any one-to-one Service Domain, microservice, application, database or team assertion.

## Accessibility requirements

Every band has a text heading and boundary. Every concept includes a short plain-language role phrase. Use dotted candidate-reference lines and solid local traceability lines, with a legend that names both meanings. Minimum final sizes are 14 pt for concepts and 12 pt for notes and connectors. Accessibility text must list each BIAN concept with the question it helps answer and state the local/physical boundary warning.

## Source references

- `[BIAN-SERVICE-LANDSCAPE-14]`
- `[BIAN-14-CORE-CONCEPTS-PV31]`
- `examples/horizon-bank/bian-mapping-register.md`

## Chapter placement and publication caption

Place immediately after the concept table in Chapter 31, section `The core concepts and the questions they answer`, and before `A Service Domain is a logical responsibility`.

Publication caption: `Figure FIG-31-02. BIAN concepts and modelling boundaries. It distinguishes BIAN reference concepts from Horizon Bank's governed local records and from later physical application, service, database and team decisions.`

## Review criteria

- Official BIAN concept names and capitalisation match the BIAN 14.0 source notes.
- Each of Service Domain, Business Scenario, Service Operation and Control Record has a distinct visible purpose.
- `HB-BIAN-02` is shown as unverified, and no exact BIAN object is invented.
- The three boundaries remain identifiable in greyscale without colour.
- At 4.5 inches wide, all labels remain at least 12 pt, no label or connector overlaps, no text is clipped, and the diagram contains no more than three connector crossings.
