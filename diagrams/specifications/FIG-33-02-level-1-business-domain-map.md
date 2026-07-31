# FIG-33-02: Level 1 business-domain map

## Purpose

Provide a complete, readable navigation map of Horizon Bank's governed Level 1 business domains so later chapters can drill down without hiding enterprise responsibilities under `other`.

## Audience

Business and enterprise architects, domain owners, portfolio teams and architecture reviewers.

## Question answered

Which governed domains constitute the full bank?

## Notation

- Notation: original Draw.io business-domain map.
- Editable source: `diagrams/source/drawio/FIG-33-02-level-1-business-domain-map.drawio`.
- Publication export: `diagrams/exported/svg/FIG-33-02-level-1-business-domain-map.svg`.
- Layout target: two-page landscape spread, maximum live area 10.0 inches wide by 7.0 inches high, with a 0.5 inch centre gutter free of critical content.

## Required elements

Show exactly these 20 Level 1 domains:

- `HB-DOM-001 Enterprise Direction and Governance`.
- `HB-DOM-010 Customer, Party, Sales and Service`.
- `HB-DOM-020 Product, Proposition and Pricing`.
- `HB-DOM-030 Deposits and Accounts`.
- `HB-DOM-040 Lending and Credit`.
- `HB-DOM-050 Payments`.
- `HB-DOM-060 Cards and Merchant Acquiring`.
- `HB-DOM-070 Corporate Banking, Cash Management and Trade Finance`.
- `HB-DOM-080 Wealth and Investments`.
- `HB-DOM-090 Securities, Custody and Asset Servicing`.
- `HB-DOM-100 Treasury, Markets, Funding, Liquidity, ALM and Capital`.
- `HB-DOM-110 Finance, Accounting, Tax and Reporting`.
- `HB-DOM-120 Enterprise Risk`.
- `HB-DOM-130 Compliance, Financial Crime and Fraud`.
- `HB-DOM-140 Banking Operations and Service Management`.
- `HB-DOM-150 Channels, Communications, Documents and Workflow`.
- `HB-DOM-160 Data, Analytics and Model Management`.
- `HB-DOM-170 Technology, Cyber Security and Resilience`.
- `HB-DOM-180 People, Suppliers and Facilities`.
- `HB-DOM-190 Legal, Audit and Corporate Secretariat`.

## Required relationships

The 20 records are peer Level 1 navigation domains under the title `Horizon Bank business-domain catalogue`. Do not draw parent-child arrows among them. Use labelled non-semantic grouping bands only:

- `Direction, customer and proposition`: `HB-DOM-001`, `010`, `020`.
- `Products and transaction services`: `HB-DOM-030` through `100`.
- `Finance, risk, control and operations`: `HB-DOM-110` through `140`.
- `Enterprise enablers and assurance`: `HB-DOM-150` through `190`.

Each domain may include a small `Level 2 drill-down in catalogue` marker. The marker is navigation, not hierarchy content in this figure.

## Main flow or structure

Use a four-band grid with equal visual weight for every domain. Place product and transaction domains centrally, with direction/customer/proposition above and finance/control/enablers below. Avoid a value-chain arrow because the domain map is structural, not sequential.

## Alternative and exception flows

Not applicable. Exceptions are modelled in value streams and process views, not in this structural domain map.

## Scope

Complete Horizon Bank Level 1 business-domain coverage.

## Exclusions

- Level 2 domains, capability ratings, processes, organisation, applications and BIAN mappings.
- Sequence, data flow, maturity heat scores or importance ranking.
- A residual `Other`, `Miscellaneous` or unlabeled support domain.

## Accessibility requirements

Every domain box includes its full ID and exact name. Group bands have text labels and distinct border treatments; colour is redundant. The centre gutter must pass between columns and contain no domain box or label. Minimum final text is 14 pt for domain names and IDs and 12 pt for group labels and drill-down markers. Accessibility text must list all 20 domains by group.

## Source references

- `[OPEN-GROUP-BIZARCH-GUIDES-2022]`
- `examples/horizon-bank/business-domains.md`

## Chapter placement and publication caption

Place immediately after the Level 1 domain table in Chapter 33, section `Navigate the bank through business domains`, and before the paragraph beginning `This portfolio prevents`.

Publication caption: `Figure FIG-33-02. Level 1 business-domain map. It provides complete Horizon Bank navigation across customer, product, transaction, finance, control, operations and enterprise-enabling responsibilities without implying process sequence or organisational hierarchy.`

## Review criteria

- All 20 IDs and names match `business-domains.md`, with none omitted, duplicated or placed under `other`.
- The four display groups are visibly explanatory only, and no peer-domain connector implies sequence or hierarchy.
- Finance, risk, operations, technology, people, legal and audit remain as prominent and readable as product domains.
- At 10.0 inches wide, all domain text remains at least 14 pt, no box enters the centre gutter, all rows and columns align, and no text is clipped or wrapped to more than three lines.
