# FIG-39-01: Lending lifecycle by product family

## Purpose

Compare the common governed credit lifecycle with the additional responsibilities required for consumer, mortgage, small and medium-sized enterprise (SME), and corporate lending.

## Audience

Credit, product, operations, risk and architecture stakeholders.

## Question answered

What remains common and what varies across consumer, mortgage, SME and corporate lending?

## Notation

Editable Draw.io lifecycle comparison using the Part V palette and shape conventions. Editable source: `diagrams/source/drawio/FIG-39-01-lending-lifecycle-product-family.drawio`. Publication export: `diagrams/exported/svg/FIG-39-01-lending-lifecycle-product-family.svg`.

## Required elements

- Common backbone: `HB-VS-05 Provide and Manage Credit`, `HB-PROC-03 Originate and Manage Credit`, `HB-CAP-041 Credit Origination`, `HB-CAP-042 Credit Assessment and Decisioning`, `HB-CAP-043 Credit Agreement and Facility Management`, `HB-CAP-044 Loan Servicing`.
- Governed concepts: Credit Application, Credit Decision, Offer, Credit Agreement, Facility, Drawdown or Loan, Repayment Schedule and Exposure Position.
- Product-family rows: consumer unsecured and mortgage under `HB-PRD-05 Consumer and Mortgage Credit`; SME and corporate under `HB-PRD-06 Business and Corporate Credit`.
- Applications `HB-APP-023 Consumer Loan Origination`, `HB-APP-024 Mortgage Origination`, `HB-APP-025 Business and Corporate Credit Origination`, `HB-APP-026 Credit Decision Management`, `HB-APP-027 Loan and Facility Servicing`, `HB-APP-028 Collateral Management`, `HB-APP-029 Limit and Covenant Management`, `HB-APP-030 Credit Exposure Aggregation`.
- Scenarios `HB-SCN-06 Originate and Disburse Consumer or Mortgage Credit` and `HB-SCN-07 Approve and Manage a Corporate Credit Facility`; authority `HB-SOR-03 Credit Exposure Authority`; controls `HB-CTRL-10 Credit Decision and Delegated Authority`, `HB-CTRL-11 Collateral Eligibility, Valuation and Lien Control` and `HB-CTRL-12 Limit, Covenant and Exposure Monitoring`.

## Required relationships

Every product-family row joins the common backbone. Consumer unsecured emphasises affordability, fraud and high-volume fulfilment. Mortgage adds property, valuation, legal completion and collateral. SME adds business evidence, guarantees and mixed automation. Corporate adds group structure, facility, sublimits, covenants and multiple drawdowns. Show decision before offer, documentation before booking, and fulfilment conditions before disbursement.

## Main flow or structure

Use a left-to-right lifecycle axis with the common backbone centred. Four aligned rows beneath it show only the material variations, reducing duplicated text. A right-hand authority panel distinguishes origination case, credit decision, booked servicing, limits, collateral and derived exposure.

## Alternative and exception flows

Show incomplete evidence, referral, conditional approval, decline, expired offer, failed documentation, failed booking and failed disbursement. Variations must be labelled as Horizon Bank author-model responsibilities, not universal product rules.

## Scope

Scope is origination through booked servicing and exposure hand-off. Chapter 40 owns detailed collections, restructuring and recovery.

## Exclusions

Exclude product prices, score thresholds, affordability formulae, legal completion rules, accounting journals, deployment topology and exact BIAN mappings.

## Accessibility requirements

Product families use row labels and distinct border patterns, not colour alone. Common versus varying elements must be explicitly tagged. All relationships have verb labels. Use solid red labelled connectors or solid red labelled callout borders for exceptions. Minimum text size after placement is 12 pt on the spread, and the central lifecycle must remain readable if printed in greyscale.

## Source references

[BCBS-CREDIT-RISK-PRINCIPLES-2025], [IFRS-9-2026], [BIAN-SERVICE-LANDSCAPE-14], Horizon Bank credit catalogues.

## Chapter placement and caption

Place immediately after the comparison table under `## What is common and what differs` and before `## Customer journey and origination process`.

Publication caption: `Figure FIG-39-01. Lending lifecycle by product family. It keeps one governed credit lifecycle while showing where consumer, mortgage, SME and corporate products require different evidence, controls and fulfilment responsibilities.`

## Publication target

Two-page spread, 9.0 by 7.0 inches.

## Review criteria

- One common lifecycle and exactly four product-family rows are visible.
- All eight application responsibilities and six shared capabilities are labelled with exact IDs and names.
- Each product-family row contains at least two material variations and no invented numerical rule.
- Decision, offer, agreement, facility or loan and exposure remain separate concepts.
- No connector crosses more than two unrelated rows and no text is below 12 pt after placement on the spread.
- No BIAN Service Domain, application or product-family equivalence is implied.
