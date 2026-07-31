# FIG-47-01: Enterprise risk and three-lines control model

## Purpose

Distinguish business ownership of risk, independent risk and compliance oversight, governing-body oversight, independent internal-audit assurance and legal advice without turning the model into a generic organisation chart.

## Audience

Board and executive stakeholders, business owners, risk and compliance leaders, internal audit, Legal and enterprise architects.

## Question answered

How do business ownership, oversight, assurance and governance responsibilities differ at Horizon Bank?

## Notation

Original Draw.io responsibility-and-control model using labelled containers and directional relationships. It is informed by the Institute of Internal Auditors Three Lines Model but must not reproduce the official graphic.

- Editable source: `diagrams/source/drawio/FIG-47-01-enterprise-risk-three-lines-control-model.drawio`
- Publication export: `diagrams/exported/svg/FIG-47-01-enterprise-risk-three-lines-control-model.svg`

## Required elements

| Role in the model | Exact governed element |
|---|---|
| Governing body | `HB-ORG-01 Group Board and Executive Governance` |
| First-line business and operations | `HB-ORG-08 Retail Banking`; `HB-ORG-09 Business and Corporate Banking`; `HB-ORG-11 Treasury and Markets`; `HB-ORG-15 Banking Operations` |
| Independent risk oversight | `HB-ORG-13 Enterprise and Financial Risk` |
| Independent compliance oversight | `HB-ORG-14 Compliance, Financial Crime and Conduct` |
| Legal advice | `HB-ORG-21 Legal` |
| Independent assurance | `HB-ORG-22 Internal Audit` |
| Governing records | business evidence; risk assessment, appetite measure and breach; compliance obligation and monitoring result; legal matter and advice; audit finding and opinion |

Show a small legend for `Business ownership`, `Oversight and challenge`, `Independent assurance`, `Governance` and `Advisory`. Legal must be labelled advisory, not a control line or assurance line.

## Required relationships

- `HB-ORG-08`, `HB-ORG-09`, `HB-ORG-11` and `HB-ORG-15` **own and operate** products, processes, transactions and their risks.
- `HB-ORG-13` **sets frameworks, monitors and challenges** first-line risk ownership; it must not be shown as owning source product records.
- `HB-ORG-14` **interprets and oversees compliance and financial-crime obligations** and **challenges** first-line control operation.
- `HB-ORG-22` **provides independent assurance to** `HB-ORG-01`; it may **assess** first- and second-line work but must not approve or operate it.
- `HB-ORG-21` **advises** `HB-ORG-01`, first-line owners and oversight functions on legal questions; it must not be shown as compliance ownership or audit assurance.
- `HB-ORG-01` **sets direction and oversees** management, risk governance and assurance follow-up.
- Shared issue or action status may flow between oversight and audit, but independent audit findings remain under audit authority. If `HB-INT-090 Risk and Assurance Finding Exchange` is shown, preserve its catalogue direction from `HB-APP-064 Enterprise Risk Management` to `HB-APP-068 Internal Audit Management` and label the edit-restriction gap.

## Main flow or structure

Use four horizontal responsibility bands: governing body at the top; first-line ownership below; independent risk and compliance oversight below that; independent internal audit at the bottom with a direct assurance line to the governing body. Place Legal to one side as an advisory function connected by labelled advice relationships. Put record examples inside their owning band so that shared information does not imply shared authority.

## Alternative and exception flows

Show an `Issue or breach` path from first line to the relevant oversight function, followed by `Challenge and remediation action` back to first line. Show an `Unresolved or material concern` escalation to `HB-ORG-01`. Show an `Independent finding` from `HB-ORG-22` to the governing body and a separate management-action follow-up, without allowing management to edit the finding.

## Scope

Scope is the accountability pattern for risk, compliance, legal and assurance.

## Exclusions

Exclude committee membership, jurisdiction-specific statutory roles, detailed control execution, case workflow, application deployment and any claim that the model is a universal organisation structure.

## Accessibility requirements

Use the Part V palette. Each band must carry a visible role label and distinct border treatment; colour is redundant. Every arrow needs a verb and visible direction. Provide reading order in the SVG from governing body to ownership, oversight, assurance and Legal. Text must remain at least 14 pt for elements and 12 pt for relationships and legend.

## Source references

- `[IIA-THREE-LINES-CURRENT]`
- `[BCBS-239]`
- `examples/horizon-bank/organisation-and-roles.md`
- `examples/horizon-bank/applications.md`
- `examples/horizon-bank/interfaces.md`

## Chapter placement and publication caption

Place immediately after the organisation trace table in `### First line, second line and independent assurance`, before `### Control objective, activity and evidence`.

`Figure FIG-47-01. Enterprise risk and three-lines control model for Horizon Bank. It distinguishes first-line business ownership, independent risk and compliance oversight, governing-body oversight, Legal advice and independent internal-audit assurance; it is not a universal organisation chart.`

## Page target

Two-page landscape spread, maximum live area 10.0 by 7.0 inches, with no critical label, relationship or arrowhead in the central 0.5-inch gutter band.

## Review criteria

- All nine governed organisation IDs above appear once and are spelled exactly as catalogued.
- The audit-to-governing-body assurance path is direct and visually distinct from management reporting.
- No arrow states or implies that second line or audit owns a first-line source record.
- Legal is visibly advisory, not part of the assurance chain.
- Every connector has a readable verb and arrowhead; there are no more than two connector crossings.
- No clipped or overlapping text; all labels meet the 14 pt and 12 pt minima at the declared spread size.
- The figure remains intelligible in greyscale and the caption limitation agrees with Chapter 47.
