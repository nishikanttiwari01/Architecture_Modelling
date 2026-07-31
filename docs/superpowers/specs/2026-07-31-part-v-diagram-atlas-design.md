# Part V Full-Bank Diagram Atlas Design

## Purpose

Create a coherent publication-quality diagram atlas for Chapters 31–56 that teaches how a full-service bank is modelled. The atlas must explain business, application, information, integration, control, deployment, migration and governance viewpoints without reducing the work to one ceremonial figure per chapter.

## Design decision

Use a layered teaching set of 57 figures. Each chapter receives the diagrams needed to answer its modelling questions. Enterprise overviews provide orientation, while focused drill-downs make lifecycle, interaction, authority, control and transition details readable.

The atlas will use:

- PlantUML for conceptual traces, sequences, state machines, dependencies, component boundaries and deployment views;
- Camunda-compatible BPMN XML for formal business-process views;
- Draw.io XML for enterprise landscapes, capability maps, heat maps and roadmaps;
- SVG as the primary publication export;
- PNG only when a preview or fallback is materially useful.

No figure will imply that a Business Architecture Industry Network (BIAN) Service Domain equals one application, deployable service, database or team. Horizon Bank catalogue identifiers and exact governed names will be used wherever the figure depicts a controlled record.

## Figure inventory

### Chapters 31–36: foundations

| ID | Chapter | Figure | Question answered | Primary format |
|---|---:|---|---|---|
| FIG-31-01 | 31 | Part V navigation and traceability | How does a banking outcome trace through BIAN reference concepts and bank-owned implementation? | PlantUML |
| FIG-31-02 | 31 | BIAN concepts and modelling boundaries | How do Service Domains, Business Scenarios, Service Operations and Control Records differ? | PlantUML |
| FIG-32-01 | 32 | Full-service bank operating model | How do customers, business lines, control functions, finance and external infrastructures work together? | Draw.io |
| FIG-32-02 | 32 | Connected banking lifecycles | How do customer, product, transaction, risk, accounting and reporting lifecycles interact? | PlantUML |
| FIG-32-03 | 32 | Deposit interest posting | What business-day, calculation, posting, accounting and communication responsibilities participate? | PlantUML sequence |
| FIG-33-01 | 33 | Horizon Bank enterprise business architecture | How do outcomes, value streams, capabilities, processes and owners connect? | Draw.io |
| FIG-33-02 | 33 | Level 1 business-domain map | Which governed domains constitute the full bank? | Draw.io |
| FIG-33-03 | 33 | Customer relationship and transaction threads | How do two representative outcomes traverse the business architecture? | PlantUML |
| FIG-34-01 | 34 | Horizon Bank application and integration landscape | Which application families and external ecosystems support the bank? | Draw.io |
| FIG-34-02 | 34 | Cross-border payment application trace | Which applications and interfaces initiate, control, clear, settle and reconcile a payment? | PlantUML sequence |
| FIG-34-03 | 34 | Integration-style portfolio | Where do API, command, event, message, batch, file and workflow interactions belong? | PlantUML |
| FIG-35-01 | 35 | Horizon Bank data-domain and authority map | What information is governed, authoritative, reconciled and reported? | PlantUML |
| FIG-35-02 | 35 | Deposit-interest accounting lineage | How does an operational calculation become an accounting and reporting fact? | PlantUML |
| FIG-35-03 | 35 | Qualified system-of-record model | Why can authority vary by information concept, lifecycle stage and legal entity? | PlantUML |
| FIG-36-01 | 36 | Critical-payment dependency map | What must continue or recover for a time-critical payment? | PlantUML |
| FIG-36-02 | 36 | Security control architecture | How do preventive, detective, responsive and recovery controls surround bank operations? | Draw.io |
| FIG-36-03 | 36 | Cyber-disruption recovery sequence | How does the bank contain, recover, reconcile and communicate after disruption? | PlantUML sequence |

### Chapters 37–48: banking domains

| ID | Chapter | Figure | Question answered | Primary format |
|---|---:|---|---|---|
| FIG-37-01 | 37 | Customer relationship lifecycle | How does a prospect become and remain a governed customer relationship? | BPMN |
| FIG-37-02 | 37 | Onboarding interaction and information authority | Which applications, decisions, records and controls participate in onboarding? | PlantUML sequence |
| FIG-38-01 | 38 | Deposit and account lifecycle | How are accounts opened, funded, serviced, charged, accrued and closed? | BPMN |
| FIG-38-02 | 38 | Deposit servicing application and data view | Which responsibilities control balances, interest, fees, statements and correspondence? | PlantUML |
| FIG-39-01 | 39 | Lending lifecycle by product family | What remains common and what varies across consumer, mortgage, SME and corporate lending? | Draw.io |
| FIG-39-02 | 39 | Credit-origination decision and interaction flow | How do application, underwriting, decision, documentation and booking collaborate? | BPMN |
| FIG-40-01 | 40 | Credit-risk lifecycle | How do limits, collateral, exposure, impairment, collections and recovery interact? | Draw.io |
| FIG-40-02 | 40 | Delinquency to recovery state model | How does an exposure move through arrears, restructuring, collection, recovery and closure? | PlantUML state |
| FIG-41-01 | 41 | Payments, clearing and settlement landscape | How do payment types, clearing arrangements, correspondents, foreign exchange and settlement fit together? | Draw.io |
| FIG-41-02 | 41 | Cross-border payment and foreign-exchange sequence | How does a payment proceed through screening, routing, correspondent and settlement responsibilities? | PlantUML sequence |
| FIG-42-01 | 42 | Card issuing, processing and acquiring model | Which responsibilities belong to issuer, processor, scheme, acquirer and merchant? | Draw.io |
| FIG-42-02 | 42 | Card transaction, fraud and dispute sequence | How do authorisation, clearing, fraud response, chargeback and settlement interact? | PlantUML sequence |
| FIG-43-01 | 43 | Corporate banking and cash-management landscape | How do relationship, liquidity, payment, collection and information services combine? | Draw.io |
| FIG-43-02 | 43 | Trade-finance instrument lifecycle | How does an instrument move from application through issuance, document handling, exposure and closure? | BPMN |
| FIG-44-01 | 44 | Wealth, securities and custody landscape | How do advice, orders, execution, portfolio records, custody and asset servicing connect? | Draw.io |
| FIG-44-02 | 44 | Investment order to asset-servicing sequence | How do suitability, order, execution, settlement, custody and corporate-action responsibilities interact? | PlantUML sequence |
| FIG-45-01 | 45 | Treasury, markets, liquidity and capital model | How do dealing, positions, funding, liquidity, asset-liability management and capital relate? | Draw.io |
| FIG-45-02 | 45 | Trade-to-position-to-ledger sequence | How does a treasury transaction affect positions, limits, collateral, liquidity and accounting? | PlantUML sequence |
| FIG-46-01 | 46 | Finance and accounting event architecture | How do operational events reach subledgers, the general ledger, reconciliation and reporting? | PlantUML |
| FIG-46-02 | 46 | Financial close and regulatory reporting process | How are adjustments, reconciliations, consolidation, approval and submission controlled? | BPMN |
| FIG-47-01 | 47 | Enterprise risk and three-lines control model | How do business ownership, oversight, assurance and governance responsibilities differ? | Draw.io |
| FIG-47-02 | 47 | Financial-crime alert to case resolution | How do screening, monitoring, investigation, escalation and reporting collaborate? | BPMN |
| FIG-48-01 | 48 | Omnichannel and shared-services landscape | How do channels, communications, documents, workflow, cases and shared services support domains? | Draw.io |
| FIG-48-02 | 48 | Address-change interaction trace | How does one customer request traverse identity, workflow, party, product and communication responsibilities? | PlantUML sequence |

### Chapters 49–56: implementation and governance

| ID | Chapter | Figure | Question answered | Primary format |
|---|---:|---|---|---|
| FIG-49-01 | 49 | Full-stack BIAN traceability model | How does a candidate BIAN mapping connect to controlled bank records and evidence? | PlantUML |
| FIG-49-02 | 49 | Mapping assessment workflow | How is a candidate mapping proposed, evidenced, challenged, verified and governed? | BPMN |
| FIG-50-01 | 50 | Service-boundary decision model | Which forces justify separating or combining application, service and team responsibilities? | PlantUML |
| FIG-50-02 | 50 | Payment responsibility boundary example | How do initiation, orchestration, routing, clearing and settlement boundaries differ? | PlantUML component |
| FIG-51-01 | 51 | Interaction-style selection model | When should an architect use API, command, event, message, batch, file, workflow or network exchange? | PlantUML |
| FIG-51-02 | 51 | Payment contract and event sequence | How do synchronous acceptance, asynchronous processing and observable outcomes combine safely? | PlantUML sequence |
| FIG-52-01 | 52 | Deployment, security and observability view | How do logical responsibilities map to runtime, trust, telemetry and operational ownership? | PlantUML deployment |
| FIG-52-02 | 52 | Resilience and recovery control loop | How do detection, decision, failover, repair, reconciliation and learning interact? | PlantUML |
| FIG-53-01 | 53 | Legacy-modernisation transition roadmap | How can responsibilities move through coexistence without losing control or traceability? | Draw.io |
| FIG-53-02 | 53 | Data-migration and cutover control flow | How are extract, transform, reconcile, approve, cut over, roll back and decommission governed? | BPMN |
| FIG-54-01 | 54 | Federated architecture governance model | Who proposes, owns, reviews, approves, stewards and assures architecture records? | Draw.io |
| FIG-54-02 | 54 | Governed repository change workflow | How does an architecture change move from proposal to evidence, decision, publication and review? | BPMN |
| FIG-55-01 | 55 | Architecture measures and quality-gate model | How do outcome, coverage, conformance, delivery and operational measures support decisions? | Draw.io |
| FIG-55-02 | 55 | Full-bank coverage audit flow | How is catalogue and scenario coverage checked reproducibly and exceptions governed? | PlantUML |
| FIG-56-01 | 56 | Integrated scenario navigation map | How do representative banking scenarios traverse the complete modelling stack? | Draw.io |
| FIG-56-02 | 56 | Practitioner modelling decision tree | Which viewpoint and notation should be selected for a given architecture question? | PlantUML |

## Production architecture

Each figure has four governed artefacts:

1. A specification under `diagrams/specifications/`.
2. Editable source under the notation-specific `diagrams/source/` directory.
3. An SVG export under `diagrams/exported/svg/`.
4. A register record and chapter caption/reference.

The specification is the contract. It defines the question, audience, scope, exclusions, controlled identifiers, relationships, accessibility rules, sources and visual acceptance criteria. Source and export names use the figure ID followed by a concise slug.

## Visual system

All figures use a common monochrome-friendly palette:

- dark blue for customer or business responsibility;
- teal for application or service responsibility;
- amber for control, risk or decision responsibility;
- purple for information, accounting or reporting;
- grey for external parties, infrastructure or context;
- red only for exceptions, failures or control breaches.

Colour never carries meaning alone. Containers, borders, icons, line styles and explicit labels provide redundant meaning. Text remains readable at intended book-page width. Overviews may use a two-page landscape spread; detailed figures target a single page.

## Complexity controls

- No figure contains the entire catalogue merely to demonstrate completeness.
- Enterprise figures show Level 1 groupings and stable identifiers.
- Detailed figures use selected governed records and provide catalogue references for omitted records.
- A process sequence is not mixed with structural decomposition unless lanes or containers make the viewpoints explicit.
- Lines are labelled with verbs or interaction types.
- Exception and repair paths appear where they materially change the architecture.
- BIAN reference concepts are visually separated from Horizon Bank-owned models.

## Production sequence

1. Register all 57 figures.
2. Create or update all 57 specifications.
3. Produce the foundation figures for Chapters 31–36.
4. Produce domain figures for Chapters 37–48.
5. Produce implementation and governance figures for Chapters 49–56.
6. Render SVG exports.
7. Visually inspect every export.
8. Insert figures, captions and explanations into chapters.
9. Run diagram, register, link, structure, terminology and book-build checks.
10. Move successfully rendered figures to `Review`; never mark them `Approved`.

## Verification

Automated verification includes:

- `python scripts/validate-diagrams.py`
- `python scripts/check-diagram-register.py`
- `python scripts/check-structure.py`
- `python scripts/check-links.py`
- `python scripts/check-terminology.py`
- `python scripts/word-count.py`
- `python scripts/build-book.py`
- `git diff --check`

Visual verification checks every exported figure for clipping, overlap, unreadable text, excessive line crossings, incorrect arrow direction, insufficient contrast, inconsistent terminology and mismatch with its chapter explanation.

## Completion boundary

This diagram task is complete only when all 57 specifications, editable sources, SVG exports, register records and chapter integrations exist and pass automated and visual review. Figures may reach `Review`, but only the author may mark them `Approved`.
