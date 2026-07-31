# FIG-33-03: Customer relationship and transaction threads

## Purpose

Trace two representative outcomes through Horizon Bank's value-stream, domain, capability, process, organisation and scenario records without collapsing those model types.

## Audience

Business and enterprise architects, process and product owners, and readers learning cross-catalogue traceability.

## Question answered

How do two representative outcomes traverse the business architecture?

## Notation

- Notation: original PlantUML traceability view.
- Editable source: `diagrams/source/plantuml/FIG-33-03-customer-relationship-and-transaction-threads.puml`.
- Publication export: `diagrams/exported/svg/FIG-33-03-customer-relationship-and-transaction-threads.svg`.
- Layout target: single page, maximum live area 4.5 inches wide by 7.0 inches high.

## Required elements

Relationship thread:

- `HB-SEG-01 Retail`.
- `HB-VS-01 Establish and Manage Relationship`.
- `HB-DOM-011 Party and Customer Management`, `HB-DOM-012 Customer Acquisition and Onboarding` and `HB-DOM-014 Customer Servicing and Exit`.
- `HB-CAP-011 Party Identity Management`, `HB-CAP-013 Customer Onboarding`, `HB-CAP-014 Customer Due-Diligence Coordination` and `HB-CAP-018 Customer Servicing`.
- `HB-PROC-105 Establish and Maintain Party and Customer Records`, `HB-PROC-106 Onboard a Customer` and `HB-PROC-108 Service, Resolve Complaints and Exit Customers`.
- `HB-ORG-07 Customer, Sales, Channels and Service`, `HB-ORG-14 Compliance, Financial Crime and Conduct` and `HB-ORG-15 Banking Operations`.
- `HB-SCN-01 Establish Retail Customer Relationship`.

Transaction thread:

- `HB-PRD-07 Payment and Cash Management`.
- `HB-VS-04 Execute and Settle Transaction`, `HB-VS-08 Resolve Exception` and `HB-VS-09 Record, Reconcile and Report`.
- `HB-DOM-051 Payment Initiation and Execution`, `HB-DOM-052 Clearing, Settlement and Correspondent Banking` and `HB-DOM-054 Payment Investigations and Reporting`.
- `HB-CAP-051 Payment Initiation`, `HB-CAP-053 Payment Clearing`, `HB-CAP-054 Payment Settlement` and `HB-CAP-057 Payment Investigation and Repair`.
- `HB-PROC-120 Initiate, Validate and Route a Payment`, `HB-PROC-121 Clear, Settle and Manage Correspondent Payments` and `HB-PROC-123 Investigate, Repair and Report Payments`.
- `HB-ORG-111 Payments Director Role`, `HB-ORG-28 Payment and Card Operations` and `HB-ORG-12 Finance, Accounting, Tax and Reporting`.
- `HB-BIAN-02 Payment Responsibility Candidate`, labelled `Unverified`.
- `HB-SCN-02 Execute Cross-Border Payment`.

## Required relationships

- Each thread begins with its segment or product context, `progresses through` its value stream or streams, `traverses` the listed domains, `needs` the listed capabilities, is `performed through` the listed processes, is `accountable to or performed by` the listed organisation records, and is `tested by` its scenario.
- In the relationship thread, identity, onboarding, due diligence and servicing contribute to the same outcome but are not drawn as a forced process sequence.
- In the transaction thread, `HB-VS-08` is an explicit repair branch and `HB-VS-09` supplies accounting and reporting evidence. `HB-BIAN-02` connects by a dotted line labelled `candidate reference assessment`, not to any one application or team.
- Every link between model types must use a verb. Do not use `equals`, `is` or unqualified `maps to`.

## Main flow or structure

Use two parallel horizontal lanes with identical model-type columns: context, value stream, domains, capabilities, processes, organisation/reference and scenario. Where a column contains several records, use a compact stacked group with full IDs. Keep the lanes visually independent so a reader can compare them without crossing connectors.

## Alternative and exception flows

Only the transaction lane has a visible exception branch, from primary transaction progression through `HB-VS-08`, `HB-CAP-057` and `HB-PROC-123`, then to the scenario outcome. The relationship lane may state `serviced or exited` in its outcome but does not require a behavioural branch.

## Scope

Two business-architecture traceability threads at catalogue level.

## Exclusions

- Application, interface, information, control, accounting or deployment detail.
- Exact BIAN objects, process timing or a complete mapping among all records.
- A claim that the columns form a universal hierarchy.

## Accessibility requirements

Give each lane a numbered heading and a one-sentence outcome. Every grouped element shows full ID and name. Use a separate line pattern for the dotted candidate-reference assessment and label it in the legend. Minimum final sizes are 14 pt for lane and element labels and 12 pt for relationships and notes. Accessibility text must read both lanes in full.

## Source references

- `[OPEN-GROUP-BIZARCH-GUIDES-2022]`
- `[BIAN-SERVICE-LANDSCAPE-14]`
- `examples/horizon-bank/value-streams.md`, `business-domains.md`, `capabilities.md`, `processes.md`, `organisation-and-roles.md`, `bian-mapping-register.md` and `scenario-catalogue.md`.

## Chapter placement and publication caption

Place after the final paragraph in Chapter 33, section `Worked thread 2: execute and settle a transaction`, and before `Heat maps, measures and evidence`.

Publication caption: `Figure FIG-33-03. Customer relationship and transaction threads. It compares two governed business-architecture traces and shows how one transaction outcome adds explicit repair, financial evidence and an unverified BIAN candidate.`

## Review criteria

- Every listed ID and name agrees with its catalogue and Chapter 33 table.
- The two lanes use the same model-type columns and have no cross-lane connector.
- The payment repair branch and unverified candidate-reference line are explicit.
- No link states or visually implies model-type equivalence.
- At 4.5 inches wide, all text remains at least 12 pt, no grouped label is clipped, each lane has a continuous readable path, and there are no connector crossings.
