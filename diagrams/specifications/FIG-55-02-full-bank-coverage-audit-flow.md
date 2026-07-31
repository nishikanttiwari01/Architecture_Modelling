# FIG-55-02: Full-bank coverage audit flow

## Purpose

Define a reproducible audit from frozen repository basis and independently governed scope through structural validation, breadth, depth, coherence, sampled source-to-outcome evidence, findings, repair and re-run.

## Audience

Architecture, assurance, internal audit, data, finance, control and repository-governance stakeholders.

## Question answered

How is full-bank catalogue and scenario coverage checked reproducibly and how are exceptions governed?

## Notation

PlantUML activity and audit-flow view using `diagrams/styles/part-v-plantuml-style.puml`.

- Editable source: `diagrams/source/plantuml/FIG-55-02-full-bank-coverage-audit-flow.puml`
- Publication export: `diagrams/exported/svg/FIG-55-02-full-bank-coverage-audit-flow.svg`

## Required elements

1. `Freeze audit basis`: repository revision, catalogue versions, BIAN version and audit date.
2. `Validate structure`: schemas, identifiers, controlled values and references.
3. `Establish required population independently`: governed domain families, products, critical operations and all 20 `HB-SCN-*` scenario records; never use existing coverage rows as their own denominator.
4. `Test breadth`: required domain and scenario has an appropriate row and chapter.
5. `Test depth`: every applicable dimension has a correctly typed governed ID; count `Pending` separately.
6. `Test coherence`: linked records can belong to the same scenario and scope.
7. `Sample source-to-outcome trace`: inspect detailed catalogues and evidence beyond the matrix.
8. `Classify findings`: `Blocking`, `Important`, `Routine`, `Observation`.
9. `Assign owner, action and verification method`.
10. `Repair and rerun the same checks`.
11. `Close only on fresh evidence`.

## Required relationships

- Decision `Structural validation passes?`; `No` stops coverage calculation.
- Decision `Required population independently defined?`; `No` returns to scope governance.
- Decisions `Breadth complete?`, `Depth complete?`, `Coherent?`, and `Sample evidence sufficient?` create findings rather than softened scores.
- `Pending` branches to `Gap population`, not `Covered`.
- Use `HB-SCN-09 Execute an Immediate Domestic Payment` and `HB-COV-010` as the sample. Show exact evidence `HB-PRD-07`, `HB-VS-04`, `HB-APP-033`, `HB-APP-034`, `HB-APP-035`, `HB-SOR-08`, `HB-INT-064`, `HB-EXT-003`, `HB-ACC-14`, `HB-REC-012`, `HB-REC-013`, `HB-CTRL-14`, `HB-CTRL-15`, `HB-CRIT-02`, `HB-TECH-009`, `HB-BIAN-02`.
- Label `HB-BIAN-02 Payment Responsibility Candidate: Pending / Unverified`; it is populated but not verified coverage.
- State the current audit basis fact from Chapter 55: 20 governed scenario records, 26 coverage rows, all 20 scenarios referenced, with unresolved row-level gaps still visible.

## Main flow or structure

Use a top-to-bottom main flow with fail-fast structural validation, then breadth, depth and coherence loops. A side sample panel traces `HB-SCN-09`. Findings enter a remediation backlog and return to the original failed stage. An authorised exception requires affected ID, scope, approver, compensating control and review or expiry condition; it is reported separately from a pass.

## Alternative and exception flows

`Structural validation passes? = No` creates a `Blocking` finding and terminates coverage calculation until repair and rerun. `Required population independently defined? = No` returns to scope governance; existing coverage rows cannot supply the denominator. `Breadth complete? = No`, `Depth complete? = No`, `Coherent? = No`, or `Sample evidence sufficient? = No` creates a severity-classified finding with owner, action and verification method, then returns after repair to the exact failed check. A `Pending` value, including `HB-BIAN-02 Payment Responsibility Candidate: Pending / Unverified`, enters `Gap population`, never `Covered`. Where policy permits an exception, the route records affected ID, scope, approver, compensating control and review or expiry condition and terminates `Authorised exception reported separately`; an unpermitted or expired exception returns to remediation. Only a fresh rerun with no unresolved blocking finding terminates `Audit evidence closed`.

## Scope

Scope is the audit method and one sample.

## Exclusions

Exclude claiming that the current 26 rows prove completeness, invented target percentages, automatic semantic approval, actual regulatory scope and closing findings without a rerun.

## Accessibility requirements

Stages are numbered 1 to 11. Every decision and finding path is text-labelled. `Pending`, `Gap`, `Defect`, `Exception` and `Pass` use distinct words and borders, not colour alone. Minimum text sizes are 14 pt and 12 pt.

## Source references

- `[BCBS-239]`
- `[BCBS-OPERATIONAL-RESILIENCE-2021]`
- `[BCBS-CORPORATE-GOVERNANCE-2015]`
- `examples/horizon-bank/coverage-matrix.csv`
- `examples/horizon-bank/scenario-catalogue.md`
- `examples/horizon-bank/bian-mapping-register.md`
- `scripts/validate_horizon_bank.py`

## Chapter placement and publication caption

Place after `### Step 9: Re-run after repair`, before `## Worked audit: immediate domestic payment`.

`Figure FIG-55-02. Reproducible full-bank coverage audit flow. The denominator comes from governed required scope, Pending remains a gap, semantic coherence and source evidence are checked beyond the matrix, and findings close only after the same checks are rerun.`

## Page target

Single-page portrait, maximum live area 4.5 by 7.0 inches.

## Review criteria

- All eleven numbered stages, six decisions, four finding severities and the remediation loop appear.
- Structural failure visibly stops coverage calculation.
- The denominator cannot be reached from existing matrix rows alone.
- The `HB-SCN-09` sample includes every listed ID and exact `HB-BIAN-02: Pending / Unverified` qualification.
- No percentage target or claim of full completeness appears.
- No more than four connector crossings and no clipped, overlapping or sub-12-pt text.
