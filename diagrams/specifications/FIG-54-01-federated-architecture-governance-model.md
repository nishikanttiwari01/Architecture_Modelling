# FIG-54-01: Federated architecture governance model

## Purpose

Show who proposes, owns, reviews, approves, stewards and assures architecture records across business, data, technology, control, legal-entity and enterprise scopes.

## Audience

Business and product owners, data and service owners, control and assurance functions, enterprise architects and repository stewards.

## Question answered

Who proposes, owns, reviews, approves, stewards and assures Horizon Bank architecture records?

## Notation

Original Draw.io governance and decision-rights model using a federated hub-and-spoke layout plus an ownership legend.

- Editable source: `diagrams/source/drawio/FIG-54-01-federated-architecture-governance-model.drawio`
- Publication export: `diagrams/exported/svg/FIG-54-01-federated-architecture-governance-model.svg`

## Required elements

- Enterprise governance: `HB-ORG-01 Group Board and Executive Governance`; `HB-ORG-24 Strategy, Architecture and Transformation`.
- Business and product: `HB-ORG-02 Product and Business Management`; `HB-ORG-121 Product Owner Role`.
- Data: `HB-ORG-17 Data and Analytics`; `HB-ORG-122 Data Owner Role`; `Steward` labelled as a distinct maintenance responsibility, not an accountable-owner synonym.
- Technology and service: `HB-ORG-16 Technology Architecture, Engineering and Operations`; `HB-ORG-123 Application Service Owner Role`.
- Risk and control: `HB-ORG-04 Risk, Compliance and Assurance`; `HB-ORG-124 Control Owner Role`.
- Independent assurance and legal scope: `HB-ORG-22 Internal Audit`; `HB-ORG-21 Legal`.
- Governed repository centre: `Stable IDs`; `Controlled names and values`; `Typed relationships`; `Sources and evidence`; `Architecture state and status`; `Scope`; `Gaps and exceptions`; `Decisions and version history`.
- Example change: `HB-APP-034 Payment Orchestration`; affected `HB-INT-036`, `HB-CTRL-15`, `HB-SOR-08`, `HB-CRIT-02`, `HB-TECH-009`, `HB-SCN-02` and `HB-SCN-09`; candidate `HB-BIAN-02` remains `Pending / Unverified`.

## Required relationships

- Business and product owners **decide definitions, outcomes and priorities**.
- Data owners **decide meaning, permitted use and authority**; stewards **maintain records and resolve quality issues**.
- Application service owners **own service health and controlled change**.
- Control owners **own control design, operation and evidence**.
- `HB-ORG-24` **maintains conventions, challenges cross-domain impacts and records material architecture decisions**, but does not approve products, accept obligations or operate payments.
- `HB-ORG-04` **challenges risk and control implications**; `HB-ORG-22` **provides independent assurance** and cannot own the design; `HB-ORG-21` **advises on legal scope**.
- `HB-ORG-01` **oversees delegated governance** without becoming the editor of every catalogue record.

## Main flow or structure

Put the governed repository at the centre. Arrange business, data, technology/service and control ownership around it. Put enterprise governance above, and Legal and Internal Audit to the side with advisory and assurance relationships. Use a second small panel to trace the `HB-APP-034` example across affected records and decision roles.

## Alternative and exception flows

Show `Scope conflict` escalating from domain or legal entity to the authorised governance level, `authorised exception` with owner and expiry, and `Independent finding` returning to accountable management for action without transferring assurance ownership.

## Scope

Scope is decision rights and repository governance.

## Exclusions

Exclude a universal committee chart, named individuals, country delegations, delivery-team structure, workflow sequence, a new conformance vocabulary and any claim that Git merge or validation equals approval.

## Accessibility requirements

Ownership types use visible text, separate shapes and border treatments. All arrows use verbs. Assurance, advice and decision relationships use different labelled line patterns. Minimum text sizes are 14 pt and 12 pt, and the model must be readable in greyscale.

## Source references

- `[BCBS-CORPORATE-GOVERNANCE-2015]`
- `[BCBS-OP-RISK-2021]`
- `[BIAN-SERVICE-LANDSCAPE-14]`
- `examples/horizon-bank/organisation-and-roles.md`
- `examples/horizon-bank/controlled-vocabularies.md`
- `examples/horizon-bank/bian-mapping-register.md`

## Chapter placement and publication caption

Place after the final subsection in `## Use federated decision rights`, before `## Make the repository a governed model`.

`Figure FIG-54-01. Federated architecture governance at Horizon Bank. Business, data, service and control ownership remain distinct around a governed repository, while enterprise architecture coordinates, Legal advises and Internal Audit provides independent assurance.`

## Page target

Two-page landscape spread, maximum live area 10.0 by 7.0 inches, with no critical content in the central 0.5-inch gutter band.

## Review criteria

- All required governed organisation and role IDs appear exactly once.
- Accountable owner, steward, service owner and control owner are visibly distinct.
- `HB-ORG-24`, Legal and Internal Audit are not shown as product, data or control owners.
- `HB-BIAN-02` remains exactly `Pending / Unverified`.
- Every exception includes owner, scope and expiry or review condition.
- No more than eight connector crossings; none crosses the gutter or an element label.
