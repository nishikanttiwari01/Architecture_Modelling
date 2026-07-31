# FIG-56-01: Integrated scenario navigation map

## Purpose

Give Part V readers one physically readable navigation view showing a fixed six-card trace and evidence footer for each of four representative scenario patterns.

## Audience

Part V readers, practising architects, reviewers and multidisciplinary banking stakeholders.

## Question answered

How do representative banking scenarios traverse the complete modelling stack, and where should a practitioner navigate for detail?

## Notation

Original Draw.io two-page navigation map with four scenario panels. Each panel has one full-width scenario header, a six-card three-column by two-row serpentine grid, and one full-width evidence footer.

- Editable source: `diagrams/source/drawio/FIG-56-01-integrated-scenario-navigation-map.drawio`
- Publication export: `diagrams/exported/svg/FIG-56-01-integrated-scenario-navigation-map.svg`

## Required elements

Use a fixed two-page spread with four bordered scenario panels. The left page contains panels 1 and 2 stacked vertically; the right page contains panels 3 and 4 stacked vertically. Every panel has one full-width scenario header, exactly six primary cards in a three-column by two-row grid, and one full-width evidence and reference footer. IDs and full governed names below are mandatory and always visible.

### Panel 1, relationship to account to payment, upper left

Header: `HB-SCN-01 Establish Retail Customer Relationship`; `HB-SCN-04 Open and Fund a Transaction Account`; `HB-SCN-09 Execute an Immediate Domestic Payment`.

1. Outcome: `Relationship and account established; payment completed or routed to investigation`.
2. Value stream: `HB-VS-04 Execute and Settle Transaction`.
3. Process: `HB-PROC-04 Execute and Settle Payments`.
4. Application: `HB-APP-034 Payment Orchestration`.
5. Authority: `HB-SOR-08 Payment Instruction and Processing Authority`.
6. Interaction: `HB-INT-064 Immediate Payment Exchange`.

Evidence/footer band: three equal evidence cells contain `HB-CTRL-15 Payment Duplicate and Idempotency Control`; `HB-REC-013 Payment Clearing Submission and Response`; `HB-TECH-009 Payments Processing Classification`. The full-width bordered exception and reference callout reads `HB-COV-002; HB-COV-004; HB-COV-010. Reject or investigate: Chapter 41`.

### Panel 2, corporate trade finance, lower left

Header: `HB-SCN-03 Issue and Settle Trade Instrument`.

1. Outcome: `Instrument resolved, closed or sent to discrepancy repair`.
2. Value stream: `HB-VS-10 Provide and Manage Trade Finance`.
3. Process: `HB-PROC-06 Originate and Service Trade Finance`.
4. Application: `HB-APP-048 Trade Finance Processing`.
5. Authority: `HB-SOR-13 Trade Finance Instrument Authority`.
6. Interaction: `HB-INT-073 Trade Finance Network Message`.

Evidence/footer band: three equal evidence cells contain `HB-CTRL-21 Trade Instrument Authority and Limit Control`; `HB-REC-021 Trade-Finance Contingent Obligation`; `HB-TECH-014 Trade Finance Classification`. The full-width reference line reads `Detail: HB-COV-014; Chapter 43`.

### Panel 3, investment through asset servicing, upper right

Header: `HB-SCN-13 Advise and Execute an Investment`; `HB-SCN-14 Safekeep Securities and Process a Corporate Action`.

1. Outcome: `Entitlement evidenced or sent to mismatch repair`.
2. Value stream: `HB-VS-06 Safeguard and Service Assets`.
3. Process: `HB-PROC-10 Safeguard and Service Securities`.
4. Application: `HB-APP-053 Corporate Actions and Asset Servicing`.
5. Authority: `HB-SOR-17 Corporate Action and Entitlement Authority`.
6. Interaction: `HB-INT-077 Corporate Action Exchange`.

Evidence/footer band: three equal evidence cells contain `HB-CTRL-24 Corporate Action Entitlement and Election Control`; `HB-REC-026 Corporate Action and Entitlement`; `HB-TECH-016 Securities, Custody and Asset Servicing Classification`. The full-width reference line reads `Detail: HB-COV-015; HB-COV-016; Chapter 44`.

### Panel 4, close, reporting and recovery, lower right

Header: `HB-SCN-16 Close the Books and Submit a Regulatory Return`; `HB-SCN-19 Recover Payment Service after Cyber Disruption`.

1. Outcome: `Reporting or recovery evidence accepted or sent to repair`.
2. Value stream: `HB-VS-09 Record, Reconcile and Report`.
3. Process: `HB-PROC-05 Record, Reconcile and Report`.
4. Application: `HB-APP-090 Resilience Orchestration and Recovery`.
5. Authority: `HB-SOR-24 Regulatory Return Authority`.
6. Interaction: `HB-INT-099 Recovery Workflow Handoff`.

Evidence/footer band: three equal evidence cells contain `HB-CTRL-40 Backup, Restore and Recovery Test`; `HB-REC-033 Regulatory Report to Governed Source`; `HB-TECH-030 Backup, Recovery and Continuity Services Classification`. The full-width reference line reads `Detail: HB-COV-018; HB-COV-023; HB-COV-024; Chapters 46, 52`.

Place one compact legend in the fixed 0.45-inch-high utility strip above the panels. Split the legend into two aligned page-local halves so no text enters the gutter: the left half defines header, outcome, value-stream, process and application roles; the right half defines authority, interaction, evidence/footer and the `Continue to card 4` reading-order label.

## Required relationships

Within each panel, place cards 1, 2 and 3 left to right in the upper row. Place card 4 directly below card 3, card 5 below card 2 and card 6 below card 1. Route cards 1 -> 2 -> 3 left to right, card 3 vertically down to card 4 with explicit label `Continue to card 4`, then cards 4 -> 5 -> 6 right to left. Arrows mean `navigate to the next viewpoint`, not runtime invocation or ownership transfer.

Use orthogonal connectors centred in the 0.08-inch horizontal gaps and 0.08-inch row gap. The card-3-to-card-4 connector is the only vertical card connector and stays within the right-hand gap channel. No connector touches the header or footer, crosses from one panel to another, or crosses another connector.

## Main flow or structure

The spread reads upper-left, lower-left, upper-right, lower-right. Inside every panel, the reading order is `header`, then `1 -> 2 -> 3`, `Continue to card 4`, `4 -> 5 -> 6`, then `evidence/footer`. Each panel is a curated navigation trace, not a claim that adjacent cards form a runtime sequence. The exact coverage rows in each footer and the cited chapter hold omitted full-stack records.

## Alternative and exception flows

Panel 1 uses the single exact outcome-card label `Relationship and account established; payment completed or routed to investigation`. Its separate footer callout represents rejection before execution and the Chapter 41 investigation route; no competing terminal label is permitted. Panel 2 points document discrepancy to Chapter 43, panel 3 points election mismatch to Chapter 44, and panel 4 points a reporting or recovery break to Chapters 46 and 52.

## Scope

Scope is a deterministic representative navigation trace for four scenario patterns, not a full catalogue matrix or runtime sequence.

## Exclusions

Exclude unlisted catalogue records, detailed process notation, product or vendor choice, jurisdiction-specific law, scheme membership, numerical targets and any claim that these representative traces prove complete coverage. Every displayed record is fixed by this specification; no optional record, identifier range, wildcard or unnamed supplementary artefact is permitted.

## Accessibility requirements

Every header, card and footer shows its required ID and full governed name directly in the figure. Panel headings are at least 14 pt; all scenario, card, legend, footer, relationship and continuation text is at least 12 pt at final spread size. Wrap text without abbreviation, clipping or font reduction. The fixed split legend defines every visual distinction. Reading order is explicit through card numbers, arrows and `Continue to card 4`.

## Source references

- `[BIAN-SERVICE-LANDSCAPE-14]`
- `[BCBS-OPERATIONAL-RESILIENCE-2021]`
- `[BCBS-239]`
- `examples/horizon-bank/scenario-catalogue.md`
- `examples/horizon-bank/bian-mapping-register.md`
- governed Horizon Bank catalogue files cited by the displayed IDs

## Chapter placement and publication caption

Place after the final paragraph of `## Scenario pattern 4: close, reporting and recovery`, before `## Service Domain assessment template`.

`Figure FIG-56-01. Four deterministic scenario panels with six-card navigation traces. Each panel presents a readable outcome, business, application, authority, interaction and evidence path; cited chapters, catalogue records and exact coverage rows retain the omitted full-stack detail.`

## Page target

Two-page landscape spread, maximum live area 10.0 by 7.0 inches, with a central 0.5-inch gutter band. Use two page-local content columns, each 4.65 inches wide, leaving 0.20 inch total at the outer edges. With the spread origin at its upper-left corner, the left content column occupies x = 0.10 to 4.75 inches, the gutter occupies x = 4.75 to 5.25 inches, and the right content column occupies x = 5.25 to 9.90 inches. Reserve y = 0.00 to 0.45 inch on each page for its half of the legend and y = 0.45 to 0.55 inch as a gap. Panels 1 and 3 occupy y = 0.55 to 3.70 inches; panels 2 and 4 occupy y = 3.75 to 6.90 inches. Each scenario panel is exactly 4.65 by 3.15 inches, with a 0.05-inch vertical gap between stacked panels.

Inside each 4.65 by 3.15-inch panel, use 0.10-inch left and right padding, leaving a 4.45-inch content width. The three card columns are exactly 1.43 inches wide with two 0.08-inch gaps: `3 x 1.43 + 2 x 0.08 = 4.45 inches`. Use a 0.64-inch full-width scenario header, two card rows exactly 0.75 inch high separated by 0.08 inch, and a 0.88-inch full-width evidence/footer band. The remaining 0.05 inch is divided between the panel's top and bottom internal padding: `0.025 + 0.64 + 0.75 + 0.08 + 0.75 + 0.88 + 0.025 = 3.15 inches`.

The footer's upper 0.68 inch repeats the same three 1.43-inch columns for one control, one reconciliation and one technology record. Its lower 0.20 inch is one 4.45-inch-wide coverage/chapter reference line; panel 1 styles that same line as the bordered exception and reference callout: `0.68 + 0.20 = 0.88 inch`. Use 12 pt text with a maximum 0.17-inch line advance. A 1.43 by 0.75-inch primary card permits four wrapped lines; a 1.43 by 0.68-inch evidence cell permits four wrapped lines; the full-width header permits three scenario lines. No card contains more than one governed record, and no abbreviation or font reduction is permitted. No text, card or connector may enter the gutter.

## Review criteria

- Exactly four bordered panels appear in the fixed two-page arrangement, two stacked panels per page, with exactly six primary cards per panel.
- Every panel has one full-width scenario header, a three-column by two-row card grid, and one full-width evidence/footer band.
- Cards 1 to 3 run left to right; card 3 connects vertically to card 4 with visible text `Continue to card 4`; cards 4 to 6 run right to left.
- Every required ID and full governed name is visible directly in its header, card or footer; no wildcard, identifier range, optional record or unspecified supplementary reference appears.
- Each panel contains one outcome card and exactly one governed record in each value-stream, process, application, authority and interaction card.
- Each full-width footer shows one exact control, one exact reconciliation and one exact technology-classification ID and name, plus exact coverage-row and chapter references.
- Panel 1 contains the exact outcome-card label `Relationship and account established; payment completed or routed to investigation`, one separate bordered exception callout, and no competing outcome label.
- The split legend occupies the two fixed 0.45-inch top strips. Headers and footers remain outside both card rows.
- The arithmetic for 1.43-inch card widths and 3.15-inch panel height balances exactly. There are zero cross-panel connectors and zero connector crossings inside panels. No content enters the central 0.5-inch gutter band.
- No clipped, abbreviated or overlapping text; panel headings are at least 14 pt and every other figure label is at least 12 pt at final spread size.
