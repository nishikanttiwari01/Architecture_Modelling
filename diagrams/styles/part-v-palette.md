# Part V Diagram Palette and Layout Rules

This visual system applies to the Part V full-bank diagram atlas. It supports consistent diagrams across PlantUML, Draw.io and Business Process Model and Notation (BPMN) sources while remaining readable in greyscale and print.

## Exact palette

| Semantic role | Stereotype | Accent and border | Light fill | Text | Meaning |
|---|---|---|---|---|---|
| Business | `<<business>>` | `#1F4E79` | `#D9E7F5` | `#0B1F33` | Customer outcomes, business responsibilities, capabilities, processes and ownership |
| Application | `<<application>>` | `#007C83` | `#D9F0F0` | `#073C3F` | Logical applications, software services, interfaces and orchestration |
| Control | `<<control>>` | `#B36B00` | `#FFF0CC` | `#4D2C00` | Decisions, risk, compliance, security controls, approvals and assurance |
| Information | `<<information>>` | `#6B4C9A` | `#ECE4F4` | `#2F1D45` | Information, data authority, accounting, reconciliation and reporting |
| External or context | `<<external>>` | `#5F6368` | `#ECEFF1` | `#25282B` | External parties, external networks, infrastructure and surrounding context |
| Exception | `<<exception>>` | `#B3261E` | `#F8DDDA` | `#4A0D09` | Failures, rejected outcomes, control breaches and repair states |
| Canvas | Not applicable | Not applicable | `#FFFFFF` | `#17212B` | Publication background and default text |
| Relationship | Not applicable | `#374151` | Not applicable | `#17212B` | Default connectors and relationship labels |

The light fills are the normal publication treatment. Accent colours are used for borders, headings and small markers, not large saturated areas.

## Colour redundancy

Colour is always a redundant cue. Every semantic element must also carry at least one non-colour cue:

- a visible stereotype or explicit role label;
- a distinct element shape appropriate to the notation;
- a labelled container or boundary;
- a line pattern explained in the legend; or
- an explicit state, control or exception word in the element label.

The legend must name the semantic role, not only show a colour swatch. A reader must be able to identify every role in greyscale, in a monochrome printout and when colour perception differs.

## Border and pattern alternatives

| Semantic role | Default border | Monochrome or dense-view alternative |
|---|---|---|
| Business | Solid, 2 pt | Solid double boundary for the primary business scope, plus `Business` label |
| Application | Solid, 1.5 pt | Rounded solid box, plus `Application` or `Service` label |
| Control | Solid, 2 pt | Double-line or heavy solid boundary, plus `Control`, `Decision` or `Assurance` label |
| Information | Solid, 1.5 pt | Data-store shape or solid box with `Information`, `Accounting` or `Report` label |
| External or context | Dashed, 1.5 pt | Dashed boundary and `External`, `Network` or `Context` label |
| Exception | Solid, 2.5 pt | Heavy border plus `Exception`, `Failure`, `Rejected` or `Repair` label |

Use dashed connectors for asynchronous, dependency or external-context relationships only when the legend defines that meaning. Use dotted connectors for evidence, traceability or optional reference relationships. Use a solid connector for the main directed flow. Do not use the same line pattern for two different meanings in one figure.

## Typography and line weights

- Typeface: Arial, with a metrically compatible sans-serif fallback if Arial is unavailable.
- Figure title: 18 pt minimum.
- Element and lane labels: 14 pt minimum in the final placed figure.
- Relationship labels, notes and legends: 12 pt minimum in the final placed figure.
- Do not reduce text below 12 pt to make a figure fit. Split the figure or use the declared two-page layout.
- Default element border: 1.5 pt.
- Primary boundary or control border: 2 pt.
- Exception border: 2.5 pt.
- Default arrow: 1.5 pt with a visible arrowhead.
- Relationship labels use a verb or interaction type and remain horizontal where practical.

## Layout targets

The current publication target is a 6 by 9 inch book page. Final placement remains subject to the publication layout review.

### Single-page target

- Maximum live figure area: 4.5 inches wide by 7.0 inches high.
- Detailed traces, sequences, state models and focused conceptual views use this target.
- Prefer one dominant reading direction, normally left to right or top to bottom.
- Keep essential text and arrowheads at least 0.15 inches inside the SVG bounds.
- If text would fall below the minimum sizes, reduce scope or split the view.

### Two-page landscape target

- Maximum live figure area: 10.0 inches wide by 7.0 inches high across a facing-page spread.
- Reserve a 0.5 inch vertical no-critical-content band centred on the gutter.
- Enterprise landscapes, domain maps and roadmaps may use this target when a single-page view cannot retain readable labels.
- Do not place identifiers, arrowheads, decision points or legend keys across the gutter band.
- State `Two-page landscape spread` in the figure specification and review ledger.

## Relationship and exception rules

- Main flows use solid dark-grey arrows.
- Asynchronous or later-notification flows use dashed arrows and an explicit interaction label.
- Traceability, evidence or candidate-reference relationships use dotted arrows and a qualifying verb.
- Exception paths use the exception accent and an explicit failure or repair label. Red is not sufficient by itself.
- Bidirectional arrows are allowed only when the relationship is genuinely symmetric. Otherwise draw and label each direction separately.
- BIAN reference elements and Horizon Bank-owned elements use separate labelled containers, even when they share a semantic colour.

## Use in PlantUML

Part V PlantUML sources include:

```plantuml
!include ../../styles/part-v-plantuml-style.puml
```

Apply one of the shared stereotypes to each semantic element. Do not hide stereotypes unless the same role is written explicitly in the element label or its enclosing boundary.
