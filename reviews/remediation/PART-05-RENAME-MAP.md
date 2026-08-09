# Part V rename map

Produced by `GLOBAL-01`. Applied 2026-08-09.

Before the rename, 23 of the 26 Part V files carried a slug whose leading term did not appear in the chapter's own title, because Part V was redesigned from a scenario-driven case study into a domain-by-domain catalogue and the filenames were never migrated. Every link resolved, so nothing was technically broken, which is why it survived.

486 references across 42 files were updated before the files were moved. All 88 relative Markdown links in the manuscript were re-checked afterwards and all resolve.

| Ch | Old filename | New filename | Title on disk |
|---|---|---|---|
| 31 | `31-introduction-to-bian.md` | `31-bian-essentials.md` | BIAN Essentials and the Case-Study Method |
| 32 | `32-bian-and-modelling-techniques.md` | `32-how-a-bank-works.md` | How a Full-Service Bank Works |
| 33 | `33-full-banking-operating-model.md` | `33-enterprise-business-architecture.md` | Enterprise Business Architecture of Horizon Bank |
| 34 | `34-bank-business-process-architecture.md` | `34-application-integration-landscape.md` | Full Bank Application and Integration Landscape |
| 35 | `35-bank-value-streams.md` | `35-information-data-architecture.md` | Enterprise Information and Data Architecture |
| 36 | `36-bian-business-scenarios.md` | `36-technology-security-resilience.md` | Technology, Security, Resilience and Operating Architecture |
| 37 | `37-customer-onboarding-scenario.md` | `37-customer-party-onboarding.md` | Customer, Party, CRM, Sales, Onboarding, KYC and Customer Servicing |
| 38 | `38-current-account-opening-scenario.md` | `38-deposits-accounts.md` | Deposits, Accounts, Term Deposits, Interest, Fees, Statements and Correspondence |
| 39 | `39-cross-border-payment-scenario.md` | `39-lending-credit.md` | Lending and Credit: Consumer, Mortgage, SME and Corporate |
| 40 | `40-consumer-loan-origination-scenario.md` | `40-collateral-limits-recovery.md` | Collateral, Limits, Exposure, Collections, Recovery and the Credit-Risk Lifecycle |
| 41 | `41-card-fraud-investigation-scenario.md` | `41-payments.md` | Payments, Clearing, Settlement, Correspondent Banking and Foreign Exchange |
| 42 | `42-corporate-cash-management-scenario.md` | `42-cards-acquiring.md` | Cards and Merchant Acquiring |
| 43 | `43-mapping-bian-to-applications.md` | `43-corporate-cash-trade.md` | Corporate Banking, Cash Management and Trade Finance |
| 44 | `44-bian-aligned-software-services.md` | `44-wealth-securities-custody.md` | Wealth, Investments, Securities, Custody and Asset Servicing |
| 45 | `45-bian-semantic-apis.md` | `45-treasury-markets-alm.md` | Treasury, Markets, Funding, Liquidity, ALM and Capital |
| 46 | `46-bian-events.md` | `46-finance-accounting-gl.md` | Finance, Accounting, General Ledger, Reconciliation, Tax and Reporting |
| 47 | `47-bian-data-architecture.md` | `47-risk-compliance-financial-crime.md` | Risk, Compliance, Financial Crime, Fraud, Audit and Legal |
| 48 | `48-bian-security-control-architecture.md` | `48-channels-workflow-shared-services.md` | Channels, Communications, Documents, Workflow, Case Management and Shared Services |
| 49 | `49-bian-deployment-operations.md` | `49-bian-mapping-method.md` | BIAN Mapping Method and Full-Stack Traceability |
| 50 | `50-legacy-to-bian-migration.md` | `50-application-service-team-boundaries.md` | BIAN-Aligned Application, Software-Service and Team Boundaries |
| 51 | `51-bian-adoption-roadmap.md` | `51-apis-events-batch-files.md` | APIs, Events, Commands, Batch, Files, Workflow and External Networks |
| 52 | `52-bian-governance.md` | `52-deployment-security-resilience-ops.md` | Deployment, Security, Resilience, Observability and Operations |
| 53 | `53-bian-success-measures.md` | `53-legacy-modernisation.md` | Legacy Modernisation, Data Migration and Transition Architecture |
| 54 | `54-bian-common-mistakes.md` | `54-governance-ownership-repository.md` | Governance, Ownership and the Architecture Repository |
| 55 | `55-bian-review-checklist.md` | `55-measures-quality-gates.md` | Measures, Quality Gates and the Full-Bank Coverage Audit |
| 56 | `56-bian-quick-reference.md` | `56-integrated-scenarios-reference.md` | Integrated End-to-End Scenarios and Practitioner Reference |

## Deliberately not rewritten

Three documents quote the old filenames as evidence of the defect and must keep them, because they describe the state of the repository on a stated date:

- `reviews/EDITORIAL-REVIEW-2026-08-08.md` section 1.3
- `reviews/part-05/part-v-current-state-audit.md`
- The verdict sections of `GLOBAL-01` and `FM-03`
