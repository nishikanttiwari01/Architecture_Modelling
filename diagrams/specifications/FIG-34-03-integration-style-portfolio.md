# FIG-34-03: Integration-style portfolio

## Purpose

Give readers a governed comparison of the seven interaction styles in Horizon Bank's interface catalogue and show where each belongs based on timing, ownership, failure and evidence semantics.

## Audience

Application and integration architects, domain owners, engineers and architecture reviewers.

## Question answered

Where do API, command, event, message, batch, file and workflow interactions belong?

## Notation

- Notation: original PlantUML conceptual portfolio view.
- Editable source: `diagrams/source/plantuml/FIG-34-03-integration-style-portfolio.puml`.
- Publication export: `diagrams/exported/svg/FIG-34-03-integration-style-portfolio.svg`.
- Layout target: single page, maximum live area 4.5 inches wide by 7.0 inches high.

## Required elements

Use seven style panels and these exact examples:

- API: `HB-INT-015 Payment Entitlement Decision` (`HB-APP-010` to `HB-APP-034`) and `HB-INT-038 Foreign Exchange Quote` (`HB-APP-039` to `HB-APP-034`).
- Command: `HB-INT-020 Onboarded Party Establishment` (`HB-APP-016` to `HB-APP-015`) and `HB-INT-036 Accepted Payment Command` (`HB-APP-033` to `HB-APP-034`).
- Event: `HB-INT-021 Party Master Change Event` (`HB-APP-015` to `HB-APP-076`) and `HB-INT-066 Intraday Settlement Position Event` (`HB-APP-036` to `HB-APP-056`).
- Message: `HB-INT-037 Payment Clearing Instruction` (`HB-APP-034` to `HB-APP-035`) and `HB-INT-073 Trade Finance Network Message` (`HB-APP-048` to `HB-APP-038` through `HB-EXT-016 Trade Finance Messaging Network`).
- Workflow: `HB-INT-035 Collections to Recovery Handover` (`HB-APP-031` to `HB-APP-032`) and `HB-INT-058 Due-Diligence Investigation Handoff` (`HB-APP-017` to `HB-APP-067`).
- Batch: `HB-INT-082 Subledger Journal Batch` (`HB-APP-058` to `HB-APP-059`) and `HB-INT-087 Regulatory Dataset Batch` (`HB-APP-082` to `HB-APP-062`).
- File: `HB-INT-071 Card Dispute Network File` (`HB-APP-044` to `HB-APP-042` through `HB-EXT-006 Card Scheme Network`) and `HB-INT-088 Regulatory Return Submission` (`HB-APP-062` to `HB-APP-078` through `HB-EXT-015 Prudential and Conduct Reporting Gateway`).

## Required relationships

- API `provides an immediate governed result to` a consumer.
- Command `requests an accountable responsibility to act`.
- Event `announces a completed or observed fact to` authorised consumers.
- Message `carries an asynchronous exchange to` a defined consumer or external boundary without being classified as a command or event.
- Workflow `transfers owned work, deadline and evidence to` another responsibility.
- Batch `delivers scheduled or grouped processing to` a consumer with population and restart controls.
- File `exchanges a governed file with` receipt, completeness and acknowledgement controls.
- Each panel includes the review questions `timing`, `producer/consumer authority`, `duplicate or replay`, `failure owner` and `evidence`. No style is presented as a maturity ranking.

## Main flow or structure

Use a seven-row portfolio, grouped under `Immediate interaction`, `Asynchronous interaction`, `Owned human or case work`, and `Scheduled or contractual exchange`. Each row contains its semantic definition and two controlled examples. Arrows remain inside example rows; no cross-row sequence is implied.

## Alternative and exception flows

Each style row includes one short exception prompt: timeout or rejection for API; duplicate or rejected action for command; duplication, ordering or replay for event; undeliverable message for message; overdue or declined hand-off for workflow; incomplete or failed restart for batch; and missing, duplicate or unacknowledged file for file.

## Scope

Logical interaction-style selection and review using representative governed Horizon Bank interfaces.

## Exclusions

- Endpoint, broker, queue, schema, protocol, retry-count or service-level design.
- A claim that all asynchronous exchanges are events or that APIs are preferable to files and batches.
- Detailed external-network membership or vendor technology.

## Accessibility requirements

Every row states the style name in text and uses the same column order. Include full interface IDs and readable short names. Exception prompts use words and an icon or border, not colour alone. Minimum final sizes are 14 pt for style names and 12 pt for examples, questions and legend. Accessibility text must list each style, its semantic purpose and both examples.

## Source references

- `examples/horizon-bank/interfaces.md`, `applications.md` and `external-networks.md`.

## Chapter placement and publication caption

Place after the interface-type table in Chapter 34, section `Integration is a portfolio of contracts`, and before `Complete interface portfolio index`.

Publication caption: `Figure FIG-34-03. Integration-style portfolio. It compares Horizon Bank APIs, commands, events, messages, workflows, batches and files by their business semantics, controlled examples and failure questions, not by a maturity ranking.`

## Review criteria

- All seven styles and fourteen interface examples match the interface catalogue, including producer, consumer and external class where applicable.
- Definitions keep command, event and message semantics distinct.
- Every row contains the five contract-review questions and a style-specific exception prompt.
- The view contains no platform, protocol or maturity ranking claim.
- At 4.5 inches wide, all text remains at least 12 pt, every row aligns, no example wraps beyond three lines, and there are no connector crossings.
