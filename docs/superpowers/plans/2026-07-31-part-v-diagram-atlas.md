# Part V Full-Bank Diagram Atlas Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Produce, render, review and integrate the approved 57-figure Part V full-bank diagram atlas for Chapters 31–56.

**Architecture:** Every figure is governed by a specification, editable notation-specific source, SVG export, diagram-register record and chapter caption. Work proceeds in independent chapter waves, but catalogue identifiers, terminology, palette, layout rules and rendering checks remain shared across the atlas.

**Tech Stack:** PlantUML, Camunda-compatible BPMN XML, Draw.io XML, SVG, Markdown, Python repository validators.

---

## File structure

- `diagrams/specifications/FIG-<chapter>-<sequence>-<slug>.md`: figure contract.
- `diagrams/source/plantuml/FIG-<chapter>-<sequence>-<slug>.puml`: PlantUML source.
- `diagrams/source/bpmn/FIG-<chapter>-<sequence>-<slug>.bpmn`: BPMN source.
- `diagrams/source/drawio/FIG-<chapter>-<sequence>-<slug>.drawio`: Draw.io source.
- `diagrams/exported/svg/FIG-<chapter>-<sequence>-<slug>.svg`: publication export.
- `DIAGRAM_REGISTER.md`: status, ownership and artefact record.
- `manuscript/part-05-bian-case-study/*.md`: figure placement, caption and textual explanation.
- `reviews/part-05/part-v-diagram-review.md`: visual, technical and accessibility review evidence.

## Shared acceptance rules

Every figure must:

- answer the question in the approved design;
- use exact governed identifiers and names when controlled records are shown;
- label important relationships and arrow direction;
- keep BIAN references separate from Horizon Bank-owned implementation;
- avoid equating Service Domains with deployable services;
- remain readable at book-page or declared two-page-spread width;
- use colour only as a redundant cue;
- show exceptions or repair paths when they materially change the model;
- render to SVG without clipped or overlapping text;
- finish at `Review`, never `Approved`.

### Task 1: Establish the shared diagram production system

**Files:**

- Create: `diagrams/styles/part-v-plantuml-style.puml`
- Create: `diagrams/styles/part-v-palette.md`
- Create: `reviews/part-05/part-v-diagram-review.md`
- Modify: `DIAGRAM_REGISTER.md`

- [ ] **Step 1: Define the common visual language**

Create the PlantUML style with dark blue business elements, teal application elements, amber controls, purple information, grey external context and red exceptions. Define font sizes, border weights, arrow styles and monochrome-safe stereotypes.

- [ ] **Step 2: Document palette and layout constraints**

Record hexadecimal colours, semantic meanings, border alternatives, minimum text sizes, page-width targets and the rule that colour never carries meaning alone.

- [ ] **Step 3: Register the complete inventory**

Add `FIG-31-02`, `FIG-32-02` through `FIG-56-02` from the approved design. Preserve the existing six records. Set specification and source status accurately, initial export status to `Planned`, and owner to `Codex`.

- [ ] **Step 4: Create the review ledger**

Add one row per figure with columns for specification, render, clipping, overlap, line crossings, arrow direction, contrast, terminology, caption agreement and reviewer outcome.

- [ ] **Step 5: Validate the register**

Run:

```powershell
python scripts/check-diagram-register.py
python scripts/validate-diagrams.py
```

Expected: both commands exit `0`.

- [ ] **Step 6: Commit**

```powershell
git add diagrams/styles DIAGRAM_REGISTER.md reviews/part-05/part-v-diagram-review.md
git commit -m "Establish Part V diagram production system"
```

### Task 2: Complete all diagram specifications

**Files:**

- Modify: `diagrams/specifications/FIG-31-01-part-v-navigation-and-traceability.md`
- Modify: `diagrams/specifications/FIG-32-01-full-service-bank-operating-model.md`
- Modify: `diagrams/specifications/FIG-33-01-horizon-bank-enterprise-business-architecture.md`
- Modify: `diagrams/specifications/FIG-34-01-horizon-bank-application-and-integration-landscape.md`
- Modify: `diagrams/specifications/FIG-35-01-horizon-bank-data-domain-and-authority-map.md`
- Modify: `diagrams/specifications/FIG-36-01-critical-payment-dependency-map.md`
- Create: the remaining 51 `FIG-31-02` through `FIG-56-02` specification files named from the approved design
- Modify: `DIAGRAM_REGISTER.md`

- [ ] **Step 1: Extend the six existing specifications**

Add controlled identifiers, exact relationships, intended chapter placement, caption, page format, source file path, export path and measurable visual acceptance criteria.

- [ ] **Step 2: Create the 51 new specifications**

For each approved figure, define purpose, audience, question, notation, required elements, required relationships, flow or structure, exceptions, scope, exclusions, accessibility, source references, chapter placement, caption and review criteria.

- [ ] **Step 3: Check specification-to-design coverage**

Compare the specification set against all 57 rows in `2026-07-31-part-v-diagram-atlas-design.md`. Confirm every ID appears exactly once and every source/export path is unique.

- [ ] **Step 4: Update specification status**

Record the approved atlas design as the authorisation baseline and set the register specification state consistently. Do not mark any figure `Approved`.

- [ ] **Step 5: Run structural checks**

```powershell
python scripts/check-diagram-register.py
python scripts/check-links.py
git diff --check
```

Expected: all commands exit `0`.

- [ ] **Step 6: Commit**

```powershell
git add diagrams/specifications DIAGRAM_REGISTER.md
git commit -m "Specify Part V full-bank diagram atlas"
```

### Task 3: Produce Chapter 31–33 foundation figures

**Files:**

- Create sources and SVGs for `FIG-31-01`, `FIG-31-02`, `FIG-32-01`, `FIG-32-02`, `FIG-32-03`, `FIG-33-01`, `FIG-33-02`, `FIG-33-03`
- Modify: Chapters 31, 32 and 33
- Modify: `DIAGRAM_REGISTER.md`
- Modify: `reviews/part-05/part-v-diagram-review.md`

- [ ] **Step 1: Build the BIAN navigation figures**

Create the traceability chain and concept-boundary figures. Use explicit relationship verbs and a separate BIAN reference container.

- [ ] **Step 2: Build the bank operating-model figures**

Create the full-service operating model, connected lifecycle model and deposit-interest sequence. Include front, middle and back-office responsibilities, controls, accounting and exceptions.

- [ ] **Step 3: Build the business-architecture figures**

Create the enterprise business architecture, Level 1 domain map and representative relationship/transaction threads.

- [ ] **Step 4: Render all eight SVGs**

Use the appropriate renderer for each source format. Confirm every declared SVG exists.

- [ ] **Step 5: Inspect and integrate**

Review every SVG at intended width. Record findings, repair defects, insert each figure near the section it explains, and add an informative caption and surrounding explanation.

- [ ] **Step 6: Validate and commit**

```powershell
python scripts/validate-diagrams.py
python scripts/check-diagram-register.py
python scripts/check-links.py
python scripts/check-terminology.py
git diff --check
git add diagrams manuscript/part-05-bian-case-study/31-introduction-to-bian.md manuscript/part-05-bian-case-study/32-bian-and-modelling-techniques.md manuscript/part-05-bian-case-study/33-full-banking-operating-model.md DIAGRAM_REGISTER.md reviews/part-05/part-v-diagram-review.md
git commit -m "Add Part V BIAN and business architecture figures"
```

Expected: all checks exit `0`.

### Task 4: Produce Chapter 34–36 foundation figures

**Files:**

- Create sources and SVGs for `FIG-34-01` through `FIG-36-03`
- Modify: Chapters 34, 35 and 36
- Modify: `DIAGRAM_REGISTER.md`
- Modify: `reviews/part-05/part-v-diagram-review.md`

- [ ] **Step 1: Build application and integration views**

Create the application landscape, cross-border payment application trace and interaction-style portfolio.

- [ ] **Step 2: Build information and authority views**

Create the data-domain map, deposit-interest accounting lineage and qualified system-of-record model.

- [ ] **Step 3: Build security and resilience views**

Create the critical-operation dependency map, security-control architecture and cyber-disruption recovery sequence.

- [ ] **Step 4: Render, inspect and repair nine SVGs**

Check density, flow direction, exact identifiers, exception paths and page-width readability.

- [ ] **Step 5: Integrate and validate**

Insert figures and captions in Chapters 34–36. Update register and review evidence.

```powershell
python scripts/validate-diagrams.py
python scripts/check-diagram-register.py
python scripts/check-links.py
python scripts/check-terminology.py
git diff --check
```

Expected: all commands exit `0`.

- [ ] **Step 6: Commit**

```powershell
git add diagrams manuscript/part-05-bian-case-study/34-bank-business-process-architecture.md manuscript/part-05-bian-case-study/35-bank-value-streams.md manuscript/part-05-bian-case-study/36-bian-business-scenarios.md DIAGRAM_REGISTER.md reviews/part-05/part-v-diagram-review.md
git commit -m "Add Part V application data and resilience figures"
```

### Task 5: Produce customer, deposits and credit figures

**Files:**

- Create sources and SVGs for `FIG-37-01` through `FIG-40-02`
- Modify: Chapters 37–40
- Modify: `DIAGRAM_REGISTER.md`
- Modify: `reviews/part-05/part-v-diagram-review.md`

- [ ] **Step 1: Build customer and onboarding views**

Create the relationship lifecycle BPMN and onboarding interaction/authority sequence.

- [ ] **Step 2: Build deposit views**

Create the deposit/account lifecycle BPMN and servicing application/data view.

- [ ] **Step 3: Build lending and credit-risk views**

Create the lending-family lifecycle, origination decision/process, credit-risk lifecycle and delinquency-to-recovery state model.

- [ ] **Step 4: Render, inspect and repair eight SVGs**

Confirm BPMN semantics, decision separation, state transitions, product-family distinctions and exact governed names.

- [ ] **Step 5: Integrate, validate and commit**

```powershell
python scripts/validate-diagrams.py
python scripts/check-diagram-register.py
python scripts/check-links.py
python scripts/check-terminology.py
git diff --check
git add diagrams manuscript/part-05-bian-case-study/37-customer-onboarding-scenario.md manuscript/part-05-bian-case-study/38-current-account-opening-scenario.md manuscript/part-05-bian-case-study/39-cross-border-payment-scenario.md manuscript/part-05-bian-case-study/40-consumer-loan-origination-scenario.md DIAGRAM_REGISTER.md reviews/part-05/part-v-diagram-review.md
git commit -m "Add customer deposit and credit domain figures"
```

Expected: all checks exit `0`.

### Task 6: Produce payments, cards, corporate and wealth figures

**Files:**

- Create sources and SVGs for `FIG-41-01` through `FIG-44-02`
- Modify: Chapters 41–44
- Modify: `DIAGRAM_REGISTER.md`
- Modify: `reviews/part-05/part-v-diagram-review.md`

- [ ] **Step 1: Build payment and settlement views**

Create the payments landscape and cross-border payment/foreign-exchange sequence.

- [ ] **Step 2: Build card views**

Create the issuing/processing/acquiring model and transaction/fraud/dispute sequence.

- [ ] **Step 3: Build corporate and trade-finance views**

Create the corporate cash-management landscape and formal trade-finance lifecycle BPMN.

- [ ] **Step 4: Build wealth and custody views**

Create the wealth/securities/custody landscape and order-to-asset-servicing sequence.

- [ ] **Step 5: Render, inspect and repair eight SVGs**

Confirm scheme, correspondent, settlement, custody, exposure, fraud and exception responsibilities remain distinct.

- [ ] **Step 6: Integrate, validate and commit**

```powershell
python scripts/validate-diagrams.py
python scripts/check-diagram-register.py
python scripts/check-links.py
python scripts/check-terminology.py
git diff --check
git add diagrams manuscript/part-05-bian-case-study/41-card-fraud-investigation-scenario.md manuscript/part-05-bian-case-study/42-corporate-cash-management-scenario.md manuscript/part-05-bian-case-study/43-mapping-bian-to-applications.md manuscript/part-05-bian-case-study/44-bian-aligned-software-services.md DIAGRAM_REGISTER.md reviews/part-05/part-v-diagram-review.md
git commit -m "Add payments cards corporate and wealth figures"
```

Expected: all checks exit `0`.

### Task 7: Produce treasury, finance, risk and shared-services figures

**Files:**

- Create sources and SVGs for `FIG-45-01` through `FIG-48-02`
- Modify: Chapters 45–48
- Modify: `DIAGRAM_REGISTER.md`
- Modify: `reviews/part-05/part-v-diagram-review.md`

- [ ] **Step 1: Build treasury and finance views**

Create the treasury/markets/liquidity/capital model, trade-to-ledger sequence, finance event architecture and close/reporting BPMN.

- [ ] **Step 2: Build risk and financial-crime views**

Create the three-lines control model and alert-to-case-resolution BPMN.

- [ ] **Step 3: Build channel and shared-services views**

Create the omnichannel/shared-services landscape and address-change interaction trace.

- [ ] **Step 4: Render, inspect and repair eight SVGs**

Confirm risk types, accounting consequences, first/second/third-line responsibilities, case ownership and channel boundaries.

- [ ] **Step 5: Integrate, validate and commit**

```powershell
python scripts/validate-diagrams.py
python scripts/check-diagram-register.py
python scripts/check-links.py
python scripts/check-terminology.py
git diff --check
git add diagrams manuscript/part-05-bian-case-study/45-bian-semantic-apis.md manuscript/part-05-bian-case-study/46-bian-events.md manuscript/part-05-bian-case-study/47-bian-data-architecture.md manuscript/part-05-bian-case-study/48-bian-security-control-architecture.md DIAGRAM_REGISTER.md reviews/part-05/part-v-diagram-review.md
git commit -m "Add treasury finance risk and shared-services figures"
```

Expected: all checks exit `0`.

### Task 8: Produce BIAN mapping, boundaries and interaction figures

**Files:**

- Create sources and SVGs for `FIG-49-01` through `FIG-51-02`
- Modify: Chapters 49–51
- Modify: `DIAGRAM_REGISTER.md`
- Modify: `reviews/part-05/part-v-diagram-review.md`

- [ ] **Step 1: Build BIAN mapping views**

Create the full-stack traceability model and mapping-assessment workflow. Show `Pending` confidence and `Unverified` verification states accurately.

- [ ] **Step 2: Build responsibility-boundary views**

Create the boundary decision model and payment boundary example without equating logical applications, services, teams or Service Domains.

- [ ] **Step 3: Build interaction views**

Create the interaction-style selector and payment contract/event sequence. Preserve exact directions for `HB-INT-015`, `HB-INT-036` and `HB-INT-037`.

- [ ] **Step 4: Render, inspect and repair six SVGs**

Confirm semantic qualifiers, boundary labels, contract direction, synchronous/asynchronous distinctions and evidence states.

- [ ] **Step 5: Integrate, validate and commit**

```powershell
python scripts/validate-diagrams.py
python scripts/check-diagram-register.py
python scripts/check-links.py
python scripts/check-terminology.py
python scripts/validate_horizon_bank.py
git diff --check
git add diagrams manuscript/part-05-bian-case-study/49-bian-deployment-operations.md manuscript/part-05-bian-case-study/50-legacy-to-bian-migration.md manuscript/part-05-bian-case-study/51-bian-adoption-roadmap.md DIAGRAM_REGISTER.md reviews/part-05/part-v-diagram-review.md
git commit -m "Add BIAN mapping boundary and interaction figures"
```

Expected: all checks exit `0`.

### Task 9: Produce deployment, modernisation and governance figures

**Files:**

- Create sources and SVGs for `FIG-52-01` through `FIG-54-02`
- Modify: Chapters 52–54
- Modify: `DIAGRAM_REGISTER.md`
- Modify: `reviews/part-05/part-v-diagram-review.md`

- [ ] **Step 1: Build deployment and resilience views**

Create the deployment/security/observability view and resilience/recovery loop.

- [ ] **Step 2: Build transition views**

Create the legacy-modernisation roadmap and data-migration/cutover BPMN.

- [ ] **Step 3: Build governance views**

Create the federated governance model and governed repository-change BPMN.

- [ ] **Step 4: Render, inspect and repair six SVGs**

Confirm logical/physical separation, trust boundaries, rollback, reconciliation, decision rights and exception expiry.

- [ ] **Step 5: Integrate, validate and commit**

```powershell
python scripts/validate-diagrams.py
python scripts/check-diagram-register.py
python scripts/check-links.py
python scripts/check-terminology.py
git diff --check
git add diagrams manuscript/part-05-bian-case-study/52-bian-governance.md manuscript/part-05-bian-case-study/53-bian-success-measures.md manuscript/part-05-bian-case-study/54-bian-common-mistakes.md DIAGRAM_REGISTER.md reviews/part-05/part-v-diagram-review.md
git commit -m "Add deployment transition and governance figures"
```

Expected: all checks exit `0`.

### Task 10: Produce measures and integrated-practice figures

**Files:**

- Create sources and SVGs for `FIG-55-01`, `FIG-55-02`, `FIG-56-01`, `FIG-56-02`
- Modify: Chapters 55 and 56
- Modify: `DIAGRAM_REGISTER.md`
- Modify: `reviews/part-05/part-v-diagram-review.md`

- [ ] **Step 1: Build measure and audit views**

Create the architecture-measures/quality-gate model and full-bank coverage audit flow.

- [ ] **Step 2: Build integrated practitioner views**

Create the scenario navigation map and modelling decision tree.

- [ ] **Step 3: Render, inspect and repair four SVGs**

Confirm measure definitions, evidence gates, scenario coverage, decision-tree outcomes and cross-chapter references.

- [ ] **Step 4: Integrate, validate and commit**

```powershell
python scripts/validate-diagrams.py
python scripts/check-diagram-register.py
python scripts/check-links.py
python scripts/check-terminology.py
git diff --check
git add diagrams manuscript/part-05-bian-case-study/55-bian-review-checklist.md manuscript/part-05-bian-case-study/56-bian-quick-reference.md DIAGRAM_REGISTER.md reviews/part-05/part-v-diagram-review.md
git commit -m "Add measures audit and integrated-practice figures"
```

Expected: all checks exit `0`.

### Task 11: Run final atlas review and repository integration

**Files:**

- Modify: `STATUS.md`
- Modify: `CHANGELOG.md`
- Modify: `DIAGRAM_REGISTER.md`
- Modify: `reviews/part-05/part-v-diagram-review.md`
- Modify: Chapters 31–56 only where final caption or explanation corrections are required

- [ ] **Step 1: Audit artefact completeness**

Verify 57 specifications, 57 editable sources, 57 SVG exports, 57 register records and 57 chapter references. Reject duplicate IDs, missing artefacts and orphan exports.

- [ ] **Step 2: Perform the final visual audit**

Open every SVG or a rendered contact-sheet representation. Check clipping, overlap, font size, line crossings, direction, contrast, terminology, legend, page-width readability and caption agreement. Record every result.

- [ ] **Step 3: Perform semantic consistency checks**

Compare every governed identifier and displayed name with the Horizon Bank catalogues. Verify no figure implies unverified BIAN equivalence or invented quantitative tolerance.

- [ ] **Step 4: Update statuses and project records**

Set completed figures to `Review`, update diagram percentages and next actions in `STATUS.md`, and add a concise `CHANGELOG.md` entry. Do not mark any chapter or figure `Approved`.

- [ ] **Step 5: Run the complete verification suite**

```powershell
python -m compileall -q scripts
python -m unittest scripts.test_validate_horizon_bank
python scripts/validate_horizon_bank.py
python scripts/check-structure.py
python scripts/check-links.py
python scripts/check-terminology.py
python scripts/validate-diagrams.py
python scripts/check-diagram-register.py
python scripts/word-count.py
python scripts/build-book.py
git diff --check
```

Expected: every command exits `0`.

- [ ] **Step 6: Commit**

```powershell
git add STATUS.md CHANGELOG.md DIAGRAM_REGISTER.md reviews/part-05/part-v-diagram-review.md manuscript/part-05-bian-case-study diagrams
git commit -m "Complete and verify Part V diagram atlas"
```

- [ ] **Step 7: Push and verify**

```powershell
git push origin main
git rev-parse HEAD
git rev-parse origin/main
git status --branch --short
```

Expected: local and remote hashes match and the working tree is clean.
