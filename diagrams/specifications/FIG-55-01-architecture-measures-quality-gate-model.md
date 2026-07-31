# FIG-55-01: Architecture measures and quality-gate model

## Purpose

Show how balanced measure families supply evidence to explicit quality gates and how gate decisions lead to progress, remediation or governed exception rather than an averaged score.

## Audience

Architecture, assurance, programme, business, data, finance, security and operations stakeholders.

## Question answered

How do outcome, coverage, conformance, delivery and operational measures support architecture decisions and quality gates?

## Notation

Original Draw.io measurement-and-gate model using three horizontal bands: definitions, evidence families and gate decisions.

- Editable source: `diagrams/source/drawio/FIG-55-01-architecture-measures-quality-gate-model.drawio`
- Publication export: `diagrams/exported/svg/FIG-55-01-architecture-measures-quality-gate-model.svg`

## Required elements

- Measure definition contract: `Decision supported`; `Population and exclusions`; `Numerator and denominator where applicable`; `Authoritative sources`; `Calculation and Pending treatment`; `Frequency and effective time`; `Owner and reviewer`; `Baseline and authorised target`; `Limitations`; `Breach action`.
- Measure families: `Outcome`, `Coverage`, `Conformance`, `Delivery`, and `Operational`.
- Example measures: payment outcome evidence; scenario relationship coverage; resolved-reference and verified-mapping conformance; delivery evidence against an authorised transition gate; critical-operation dependencies with tested recovery evidence. Risk evidence, such as an unresolved dependency or control weakness, supports the applicable outcome or operational measure and gate decision; it is not a replacement measure category.
- Seven gates: `1 Catalogue integrity`; `2 Semantic and BIAN integrity`; `3 Scenario completeness`; `4 Information and financial integrity`; `5 Security, resilience and operations`; `6 Transition readiness`; `7 Governance and publication`.
- Gate outcomes: `Pass with evidence`; `Fail and remediate`; `Authorised bounded exception where permitted`; `Not assessed`.
- Control notes: `Pending is a gap, not completed coverage`; `A blocking defect cannot be averaged away`; `Author and diagram approval remain manual gates`.

## Required relationships

Measure definitions **produce reviewable evidence**; measure families **inform one or more gates**; gate entry evidence **is checked against explicit pass conditions**; a failed gate **creates an owned finding and remediation action**; a bounded exception **requires scope, approver, compensating control and review or expiry condition**; fresh evidence **re-enters the same gate**. No line may imply that a high aggregate score overrides a failed blocking gate.

Use dotted links from coverage and delivery measures to outcome decisions to show that they are supporting indicators, not proof. Connect `verified-mapping conformance` to Gate 2 and show that Horizon Bank BIAN candidates remain `Pending / Unverified` until separate evidence is accepted. Connect risk evidence to the outcome or operational measure it qualifies, never to a sixth family card.

## Main flow or structure

Top band: measure definition contract. Middle band: five measure-family cards with examples. Bottom band: seven numbered gates flowing to a common decision block and remediation loop. Place the three control notes in a heavy-bordered side panel.

## Alternative and exception flows

Show `No authorised target` leading to baseline or gap recording rather than invented target; `Pending` counted in the gap population; `Blocking defect` leading directly to fail; and `Exception not permitted or expired` leading to fail and remediation.

## Scope

Scope is the relationship between measures and gates.

## Exclusions

Exclude actual performance values, invented thresholds or percentages, regulatory applicability, automated author approval, a claim that catalogue validity proves operational effectiveness, and a final repository conformance vocabulary.

## Accessibility requirements

Every family, gate and outcome is numbered or named. Pass, fail, exception and not-assessed use text and distinct borders, never green/red alone. Arrows carry verbs. Minimum text sizes are 14 pt and 12 pt, and the model remains readable in greyscale.

## Source references

- `[BCBS-239]`
- `[BCBS-OPERATIONAL-RESILIENCE-2021]`
- `[BCBS-CORPORATE-GOVERNANCE-2015]`
- `examples/horizon-bank/controlled-vocabularies.md`
- `examples/horizon-bank/bian-mapping-register.md`
- `examples/horizon-bank/coverage-matrix.csv`

## Chapter placement and publication caption

Place after `### Gate 7: Governance and publication`, before `## Audit the full-bank coverage matrix reproducibly`.

`Figure FIG-55-01. Balanced architecture measures and evidence-based quality gates. Delivery and coverage measures support review but do not prove outcomes; a blocking gate failure cannot be averaged away, and Pending remains a visible gap.`

## Page target

Two-page landscape spread, maximum live area 10.0 by 7.0 inches, with no critical content in the central 0.5-inch gutter band.

## Review criteria

- All ten measure-definition fields, five families, seven numbered gates and four outcomes appear.
- `Pending is a gap`, `blocking defects cannot be averaged`, and manual approval are visible verbatim.
- No target, percentage, threshold or actual performance value is invented.
- Gate failure has an owned remediation loop and cannot connect directly to publication.
- Every bounded exception shows all four required attributes.
- No more than eight connector crossings; none crosses the gutter or obscures text.
