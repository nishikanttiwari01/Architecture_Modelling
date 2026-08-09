---
task_id: "CH-11-infrastructure-deployment"
file: "manuscript/part-02-modelling-languages/11-infrastructure-deployment-modelling.md"
part: "II"
phase: 2
current_words: 8126
target_words: 6500
grade: "B-"
passes: "Pass A, Pass B, Pass C, Rule 3, Rule 10"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-11-infrastructure-deployment: Infrastructure and Deployment Modelling

**File:** `manuscript/part-02-modelling-languages/11-infrastructure-deployment-modelling.md`
**Now:** 8126 words, grade B-. **Target:** 6500 words.
**Run:** Pass A, Pass B, Pass C, Rule 3, Rule 10
**Part's exclusive job:** Teach the notation. Symbols, glyphs, arrowheads, markers, and how to draw one from a blank page.

## Verdict from the review

The strongest chapter in Part II on substance and the one most in need of cutting. Longest in the part at 8,126 words, twice the length of the C4 chapter, in a book whose subtitle sells C4.

Genuinely good: the Kubernetes section is accurate and current, including a precise statement of the project's Gateway API position; the cloud responsibility matrix refuses to draw one identical provider boundary and gives five rows instead; RTO and RPO are correctly framed as objectives not guarantees; and line 335 is the sentence most infrastructure chapters fail to write: "Replication is not a backup, and redundant boxes alone do not prove resilience."

Line 260 is the most actionable sentence in Part II: "Avoid vague claims such as 'scales automatically'. Say what scales, what signal is used, what dependency might saturate first and who owns the limit." There should be forty of these and there are about six.

**Infrastructure as Code is absent.** In a 2026 chapter on infrastructure modelling with a ten-row tooling table, there is no Terraform, Pulumi, CloudFormation, Bicep or CDK, and no treatment of the live question: should the diagram be generated from the IaC, or is it a separate artefact that will drift?

## What to fix

1. **Cut roughly 1,600 words**, all of it from the deployment-notation overlap. The section 'UML and C4 deployment diagrams' re-teaches Chapter 4's deployment section and Chapter 5's deployment section; all three make the same node/artefact/container-is-not-Docker points. Under the one-job-per-part contract Chapter 4 keeps UML deployment and Chapter 5 keeps C4 deployment; **Chapter 11 reduces to a cross-reference plus the physical-realisation material that is unique to it.**
2. **Add Infrastructure as Code** and the diagram-from-code question. This is the chapter's biggest gap.
3. **Add SLIs, SLOs and error budgets** to the observability section. It cites OpenTelemetry and discusses alerting and dashboards without the central design decision: alerting on symptoms via SLOs versus alerting on causes. Note that 'error budget' appears **zero times in the whole manuscript**.
4. **Add the four DR tiers** (backup and restore, pilot light, warm standby, multi-site active/active). The chapter currently has one warm-standby example. One table.
5. **Add** service mesh, DNS, CDN, TLS termination and certificate management to the network topology material; blue-green and canary to the environments section; cost as an architectural dimension; chaos engineering or game days, since line 327 asks 'How is the recovery plan validated?' and never answers.
6. **Notation plate FIG-11-00:** UML deployment node, device, execution environment and artefact shapes, plus C4 deployment node and container instance. Line 98 tells the reader UML distinguishes Device from ExecutionEnvironment nodes and shows no way to tell them apart on paper.
7. **Use `[INFRA-DIAGRAM-TOOL-GUIDANCE-2026]` in the body or remove it.**
8. **Review checklist is 20 items** including 'Diagram sources and SVG or PNG exports exist for FIG-11-01 through FIG-11-06', a build check. Rule 5.
9. Eleven ordinal mistakes. Ten `answers:` openers. Five near-identical 'Read the figure...' paragraphs. Six `Accessibility text:` paragraphs. Six uses of 'you' in 8,126 words.
10. Rule 12: first-person passage. Hook: a resilience diagram that showed two boxes sharing one database.

## Definition of done

- [ ] Word count at or below 6,500.
- [ ] The UML and C4 deployment duplication is removed and cross-referenced.
- [ ] IaC, SLO/error budgets and the four DR tiers are present.
- [ ] FIG-11-00 plate exists.
- [ ] Review checklist at 8 items or fewer, no build checks.

## Do not

- **Do not cut the cloud responsibility matrix, the three-physical-realisations device, or the Kubernetes concept table with its Beginner caution column.** These are the chapter's contributions.
- Do not cut line 260. Write more like it.
