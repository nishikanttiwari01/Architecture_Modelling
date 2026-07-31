# FIG-49-02: Mapping assessment workflow

## Purpose

Define a formal, reviewable workflow for proposing, evidencing, challenging, verifying and governing a BIAN candidate mapping.

## Audience

Architecture teams, BIAN mapping stewards, business owners, independent reviewers and governance stakeholders.

## Question answered

How is a candidate mapping proposed, evidenced, challenged, verified and governed while `Pending` and `Unverified` remain honest states?

## Notation

Camunda-compatible BPMN 2.0 collaboration with BPMN Diagram Interchange coordinates.

- Editable source: `diagrams/source/bpmn/FIG-49-02-bian-mapping-assessment-workflow.bpmn`
- Publication export: `diagrams/exported/svg/FIG-49-02-bian-mapping-assessment-workflow.svg`

## Required elements

- Expanded pool `Horizon Bank mapping governance` with lanes `Proposer`, `BIAN mapping steward`, `Business and architecture reviewers`, and `Authorised decision owner`.
- Collapsed external pool `Official BIAN 14.0 artefact source` used only for a message exchange requesting or obtaining versioned evidence.
- None start event `Mapping need identified`.
- User tasks `Define decision and scope`, `Establish governed Horizon Bank responsibility`, `Inspect exact BIAN 14.0 artefact`, `Compare purpose, lifecycle, authority, information and exclusions`, `Record source, confidence and verification separately`, `Challenge semantic fit and many-to-many rationale`, `Resolve review findings`, `Make governance decision`, and `Publish evidence and review trigger`.
- Business-rule task `Classify assessment conclusion` producing `Strong semantic fit`, `Partial overlap`, `Composite requirement` or `No useful match`.
- Exclusive gateways `Official artefact available?`, `Evidence sufficient for independent review?`, `Review findings resolved?`, and `Decision` with labelled outcomes.
- End events `Candidate remains Pending / Unverified`, `Candidate accepted with recorded qualification`, `Candidate rejected`, and `Revision required`.
- Data objects `Scope statement`, `Horizon Bank responsibility trace`, `Versioned BIAN evidence`, `Semantic comparison`, `Mapping assessment`, and `Review decision`; data store `examples/horizon-bank/bian-mapping-register.md`.
- A timer boundary event on `Resolve review findings` labelled `Review date reached`, leading to `Revision required` rather than silent approval.

## Required controlled example

Use `HB-BIAN-02 Payment Responsibility Candidate` in a callout with the exact values `Proposed`, `Author model`, `Pending`, `Unverified`, and `Exact BIAN 14.0 objects and many-to-many rationale pending`. It is an example record, not a preselected workflow outcome.

## Required relationships

If the official artefact is unavailable, the flow must update the register with explicit evidence gap and end at `Candidate remains Pending / Unverified`. Independent review occurs only after source, scope, comparison and exclusions are recorded. Review findings loop through resolution and re-review. The decision owner may accept a qualified relationship, reject it or require revision; no path changes confidence or verification merely because a file was merged.

Sequence flows remain within the Horizon Bank pool. Evidence exchange with the BIAN source uses message flows. The external pool performs no Horizon Bank decision task.

## Main flow or structure

The main flow defines scope, establishes the Horizon Bank responsibility, inspects the versioned source, compares semantics, records source and status fields, obtains independent challenge, makes an authorised decision and publishes the evidence with a review trigger.

## Alternative and exception flows

Unavailable official evidence ends at `Candidate remains Pending / Unverified`. Insufficient evidence returns to source gathering. Unresolved findings loop through revision and re-review. The timer path ends at `Revision required` rather than silently changing status.

## Scope

Scope is mapping governance.

## Exclusions

Exclude licensing or download mechanics, copied BIAN content, implementation design, API conformance, physical service boundaries, numerical scoring and automatic decision by validation tooling.

## Accessibility requirements

Every gateway branch and end state has text, and `Pending / Unverified` is written explicitly. BPMN symbols and lane labels carry meaning independently of colour. Main flow reads left to right; loops return below the main line. Labels meet 14 pt and 12 pt minima.

## Source references

- `[BIAN-14-MAPPING-PV49-52]`
- `research/bpmn/omg-bpmn-2.0.2.md`
- `examples/horizon-bank/bian-mapping-register.md`
- `examples/horizon-bank/controlled-vocabularies.md`

## Chapter placement and publication caption

Place after `### 8. Review and maintain the evidence`, before `## Worked trace: cross-border payment`.

`Figure FIG-49-02. BPMN workflow for assessing and governing a BIAN candidate mapping. A candidate remains Pending and Unverified until versioned evidence, semantic comparison, independent review and an authorised decision support a qualified conclusion.`

## Page target

Single-page portrait, maximum live area 4.5 by 7.0 inches.

## Review criteria

- Four lanes, one external pool, nine user tasks, one business-rule task, four gateways, four end events, six data objects, one data store and one timer event are present.
- The unavailable-source path ends at exact text `Candidate remains Pending / Unverified`.
- `HB-BIAN-02` retains all five exact controlled values and is never labelled verified.
- No sequence flow crosses pool boundaries; BIAN evidence uses message flow.
- All gateway exits are labelled and each review loop has a visible return arrow.
- No clipping, overlap or gateway-arrow ambiguity; at most five connector crossings.
