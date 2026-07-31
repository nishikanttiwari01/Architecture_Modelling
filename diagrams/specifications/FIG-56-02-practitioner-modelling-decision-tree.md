# FIG-56-02: Practitioner modelling decision tree

## Purpose

Provide a final Part V question-first decision tree for selecting the minimum coherent viewpoint and notation needed to analyse one banking scenario.

## Audience

Part V readers, practising business, enterprise, solution, data, security and operations architects and multidisciplinary reviewers.

## Question answered

Which viewpoint and notation should be selected for a given architecture question, and which complementary view is required before the scenario can be reviewed coherently?

## Notation

PlantUML decision tree using `diagrams/styles/part-v-plantuml-style.puml`.

- Editable source: `diagrams/source/plantuml/FIG-56-02-practitioner-modelling-decision-tree.puml`
- Publication export: `diagrams/exported/svg/FIG-56-02-practitioner-modelling-decision-tree.svg`

## Required elements

1. `Is the trigger, observable outcome, scope and owner explicit?` If no, create or refine a governed `HB-SCN-*` scenario record.
2. `Is the question about banking responsibility or reference alignment?` Use a capability/process/responsibility view and a qualified BIAN assessment; never a deployment view.
3. `Is human work, message exchange, timing, escalation or exception routing central?` Use BPMN.
4. `Is software-system or component structure central?` Use C4 or a UML component view at one abstraction level.
5. `Is runtime ordering, request/response, command, event or failure central?` Use a UML sequence, C4 dynamic or event-flow view.
6. `Is entity state or lifecycle central?` Use a UML state machine.
7. `Is information meaning, authority, movement or lineage central?` Use conceptual/logical data, data-flow or lineage views.
8. `Is deployment placement, trust, telemetry or recovery central?` Use focused deployment, trust-boundary, observability, dependency or recovery views rather than one overloaded diagram.
9. `Is current-to-target change central?` Use current, transition and target views plus roadmap and migration flow.
10. `Does the scenario change financial or governed state?` Add accounting-event and reconciliation trace.
11. `Are control evidence and critical-operation consequences visible?` Add control and operations trace if no.
12. `Is the selected view sufficient for the named decision?` If no, add the smallest complementary view; if yes, verify IDs, sources, gaps and quality gates.

## Required outcomes and guardrails

Outcome cards: `Responsibility and BIAN assessment`; `BPMN process/collaboration`; `C4 or UML structure`; `UML sequence/C4 dynamic/event flow`; `UML state machine`; `Data model/flow/lineage`; `Deployment/trust/observability/recovery`; `Transition roadmap and migration flow`; `Accounting and reconciliation trace`; `Control and critical-operation trace`; `Integrated scenario pack`.

Guardrails: `One diagram, one primary question`; `Several small coherent views beat one mixed-abstraction picture`; `BIAN candidate does not equal application, service, database or team`; `Process, structure and deployment are distinct`; `Authority is qualified by purpose and lifecycle`; `Pending and Unverified remain visible`; `No quantitative tolerance without evidence`.

## Required relationships

`Is the trigger, observable outcome, scope and owner explicit? = No` leads to `Create or refine governed HB-SCN-* scenario record`, then returns to question 1; `Yes` enters the primary-view questions. Questions 2 to 9 use labelled `Yes -> Primary view` edges to their corresponding outcome cards and `No -> Next question` edges in order. Every primary outcome converges on question 10. `Does the scenario change financial or governed state? = Yes` adds `Accounting and reconciliation trace`; `No` proceeds to question 11. `Are control evidence and critical-operation consequences visible? = No` adds `Control and critical-operation trace`; `Yes` proceeds to question 12. Both complementary outcomes connect to question 12 with `Add complementary view`. `Is the selected view sufficient for the named decision? = No` leads to `Add the smallest complementary view` and loops back to question 12; `Yes` leads through `Verify IDs, sources, gaps and quality gates` to terminal `Integrated scenario pack ready for review`. `Question mixes concerns` branches to `Split into separate views` before rejoining sufficiency review. `No governed ID or source` terminates at `Record governed gap before publication`; `BIAN exact object unavailable` terminates at `Pending / Unverified`; `Physical or quantitative evidence absent` terminates at `Logical view with explicit limitation`. No exception path may bypass the sufficiency check or the gap outcome.

## Main flow or structure

Use a top-to-bottom decision tree. Questions 2 to 9 select a primary view. Questions 10 and 11 add mandatory complementary financial/control views when applicable. Question 12 ends in the integrated scenario pack or loops back to add one complementary view. Put the seven guardrails in a fixed side panel.

## Alternative and exception flows

Show `Question mixes concerns` leading to split into separate views; `No governed ID or source` leading to record a gap before publication; `BIAN exact object unavailable` leading to `Pending / Unverified`; and `Physical or quantitative evidence absent` leading to a logical view with explicit limitation.

## Scope

Scope is Part V practitioner selection.

## Exclusions

Exclude re-teaching notation syntax, choosing a software tool or vendor, implying one notation is universally superior, replacing Chapter 57's broader selector, and filling gaps with plausible uncontrolled names.

## Accessibility requirements

Number all twelve questions. All branches say `Yes`, `No`, `Primary view` or `Add complementary view`. Outcome cards state notation and question. Shapes, borders and text distinguish primary, complementary, guardrail and exception roles without colour. Minimum text sizes are 14 pt and 12 pt.

## Source references

- `[BIAN-SERVICE-LANDSCAPE-14]`
- `GLOSSARY.md`
- `examples/horizon-bank/scenario-catalogue.md`
- `examples/horizon-bank/bian-mapping-register.md`
- Chapters 4 to 13 and Chapters 49 to 55

## Chapter placement and publication caption

Place immediately after the numbered list in `## Implementation decision tree`, before `## Common integrated-modelling mistakes`.

`Figure FIG-56-02. Practitioner decision tree for selecting an integrated banking-scenario model set. The architecture question selects one primary view, while financial integrity, controls, operations and transition add focused complementary views where the scenario requires them.`

## Page target

Single-page portrait, maximum live area 4.5 by 7.0 inches.

## Review criteria

- All twelve numbered questions, eleven outcome cards and seven guardrails appear.
- Every branch is labelled and every primary-view outcome can reach the final sufficiency check.
- Financial-state scenarios cannot reach the integrated pack without accounting and reconciliation.
- Missing BIAN evidence ends at exact text `Pending / Unverified`, not a guessed object.
- No quantitative tolerance or vendor/tool selection appears.
- No more than five connector crossings and no clipped, overlapping or sub-12-pt text.
