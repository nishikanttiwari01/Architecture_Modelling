# FIG-36-01: Horizon Bank BIAN Business Scenario method

- **Status:** Author-approved for production
- **Specification checkpoint:** Author-authorised chapter programme and figure production checkpoint, 2026-07-12

## Purpose

Show a reusable path from a scoped banking event to candidate BIAN Service Domain interactions and complementary local models, review evidence and governed change.

## Audience

Beginner architects, banking analysts, process designers and integration teams.

## Question answered

How should Horizon Bank create and validate a BIAN-aligned Business Scenario without treating it as a prescribed process or implementation design?

## Notation

Original PlantUML method flow, not formal BIAN, BPMN or UML notation.

## Required elements

- Business objective, trigger, outcome and scope.
- Plain-language narrative including alternative outcomes.
- Candidate BIAN 14.0 Service Domains, responsibilities and exchanged intent.
- Business Scenario interaction view.
- Separate human activity, decision, process, application, interface, event, data and control views.
- Review against source version, local evidence, ownership and gaps.
- Governed scenario record and feedback.
- Horizon Bank example: customer onboarding possible-screening-match event, without invented Service Domain names.

## Required relationships

Use labelled arrows: `frames`, `derives candidate responsibilities`, `models logical interactions`, `is complemented by`, `is validated against`, `records`, and `feeds back`. State that mappings are candidate and many-to-many.

## Main flow or structure

Use a compact portrait feedback flow from framing through narrative, BIAN assessment, logical interactions, complementary views, validation and governed recording.

## Alternative and exception flows

The feedback arrow returns governance findings to framing. Alternative business outcomes are represented in the narrative step rather than expanded as a detailed process.

## Scope

Teach the method, not the full Chapter 37 onboarding scenario. Exclude detailed BPMN, API paths, deployment, unverified Service Domain names, and any equation of Service Domain with process step, team, application or microservice.

## Exclusions

Detailed BPMN, API paths, deployment, unverified Service Domain names and one-to-one implementation mappings are excluded.

## Accessibility requirements

Use light backgrounds, dark text, explicit relationship labels and redundant headings. Native SVG and PNG must be no wider than 760 pixels and preferably no taller than 950 pixels, with node and relationship text at least 11 pixels. Do not use colour alone.

## Source references

- `research/bian/bian-service-landscape-14.0.md`
- `research/bian/bian-introduction-how-to-guide-v7.md`
- `research/bian/bian-portal-2026.md`

## Review criteria

- The flow is readable at book-page width with no clipping or overlap.
- Business Scenario, BPMN process and technical interaction are distinct.
- BIAN mappings remain candidate, versioned and reviewable.
- No Service Domain becomes an automatic process step or microservice.
- Status remains `Review`, never `Approved`.

## Production review, 2026-07-12

PlantUML produced native 566 by 712 pixel SVG and PNG exports. SVG inspection confirms 12-pixel node text, 11-pixel relationship text and a 14-pixel title. Original-resolution visual review found no clipping, overlap or ambiguous direction. The feedback path, BIAN cautions and complementary-model separation agree with the chapter. Status remains `Review`.
