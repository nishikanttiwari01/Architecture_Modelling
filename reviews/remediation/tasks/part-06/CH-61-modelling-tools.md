---
task_id: "CH-61-modelling-tools"
file: "manuscript/part-06-practical-reference/61-modelling-tools-diagrams-as-code.md"
part: "VI"
phase: 2
current_words: 4705
target_words: 3000
grade: "C"
passes: "Pass A (extended), Pass B, Pass C, Rule 7, Rule 8"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-61-modelling-tools: Modelling Tools and Diagrams as Code

**File:** `manuscript/part-06-practical-reference/61-modelling-tools-diagrams-as-code.md`
**Now:** 4705 words, grade C. **Target:** 3000 words.
**Run:** Pass A (extended), Pass B, Pass C, Rule 7, Rule 8
**Part's exclusive job:** Lookup form only. Tables, matrices, decision trees. No teaching apparatus.

## Verdict from the review

**Part VI is a reference in name and an essay in form.** 53% continuous prose, 14.5% tabular, with the full teaching apparatus of a chapter in every one of its seven chapters: six scaffolding sections, reader outcomes, a practical exercise with a model answer, and a review checklist.

The genuinely reference-shaped material is the seven `## Quick-reference summary` sections, about 2,500 words. The other 30,000 are the essay that generated them.

**About 45% of Part VI, roughly 14,500 words, restates material the reader already has.** Not by copy-paste. Measured 4-gram overlap is 0.3% to 3.0%. It is *re-derivation*, which is worse: two competing statements of the same rule that now have to be reconciled rather than deduplicated.

## What every Part VI chapter must now do

1. **Lose the teaching apparatus entirely.** Pass A applies, and in Part VI it also removes `## Practical exercise` and the "A strong answer... A weak answer..." device, which appears seven times. A reference section does not set homework.
2. **Convert prose to tables.** Target at least 50% tabular. If a rule can be a row, it is a row.
3. **Cut every re-derivation and cross-reference instead.** The chapter that owns the material under the one-job-per-part contract keeps it in full.
4. **Feed the appendices.** The ~19,000 words removed from Part VI are the raw material for Appendices A to H. Do not discard them; move them. See `tasks/appendices/`.
5. **Cut `rather than`.** It appears **75 times in 32,464 words**, roughly once every 430 words. Individually each construction is good; collectively the reader predicts the second half of every sentence. Halve it.

---

## This chapter

Correct on what it covers, and the pipeline section is strong. Three serious problems.

**It recommends a product it has just reported as end-of-life.** The chapter states that Structurizr's home page linked to a cloud end-of-life announcement and a successor named vNext, records "Cloud end of life announced; vNext introduced" in its volatile-facts table, and then twelve lines later recommends **Structurizr DSL** as the unqualified first choice for C4, in a chapter whose purpose promises *"a toolchain that still works in two years."* This is the chapter's central editorial failure.

**The landscape is roughly a third of the real 2026 market.** Absent from the entire manuscript: **likec4, IcePanel, Excalidraw, Backstage/TechDocs, Kroki, and all ADR tooling** (adr-tools, log4brains, adr-manager), despite ADRs being a named required artefact in Chapters 58, 60, 62 and 63. **D2** appears once, in an export list, never described. **Graphviz** appears only as PlantUML's dependency. Miro, LucidChart and BizzDesign appear once each outside this chapter. Sparx EA, the market-leading repository tool, gets one paragraph and no table row.

**Its source-hygiene claim is false as written.** *"Every product claim below was checked on 6 August 2026"* is contradicted by two of its own references dated *"accessed 30 June 2026"*.

**PlantUML licensing is wrong.** Stated flatly as GPLv3+; PlantUML ships under several licences depending on distribution. For a corporate reader this is the single most consequential fact to get wrong, because it drives a legal review the LGPL and MIT distributions would not require.

And the chapter hedges its way out of its own job: *"Editions and features change, so check the vendor's site rather than any book."* In a book, that is an abdication.

## What to fix

1. **Resolve the Structurizr recommendation.** Either recommend it with the transition stated in the same sentence and a named alternative, or recommend likec4 or another current option. The current position is not defensible.
2. **Rebuild the comparison table** to cover the real landscape: PlantUML, C4-PlantUML, Mermaid, D2, Graphviz, Structurizr DSL, likec4, IcePanel, draw.io, Excalidraw, Archi with coArchi, Sparx EA, BizzDesign, Camunda Modeler, Kroki. One row each with licence, notation coverage, source format, CI story and maintenance risk.
3. **Add ADR tooling.** ADRs are a required artefact in four chapters and no tool for them exists anywhere in the book.
4. **Add Backstage and TechDocs**, and reconcile with Chapter 63, which describes a bespoke Git repository with hand-written validators and never mentions that a maintained platform exists for exactly this.
5. **Correct the PlantUML licensing statement** in both the prose and the volatile-facts table.
6. **Fix or remove the blanket 'checked on 6 August 2026' claim.** Per-row access dates, or no claim.
7. **Replace the 'check the vendor's site rather than any book' hedge** with a dated snapshot plus a stated re-check interval. A tool chapter must commit to something.
8. **Propagate the tool-version caveat** to Chapters 57, 58, 59, 60 and 63, which all cite ArchiMate 4 as normative without it (`GLOBAL-04`).
9. Run Pass A and convert to reference form; target 3,000 words.
10. This chapter declares 'produces no figure' and embeds one. Fix, and fix `STATUS.md`.
11. Rule 12: first-person passage. Hook: a toolchain that was abandoned and why.

## Definition of done

- [ ] The Structurizr recommendation is consistent with its own EOL report.
- [ ] At least twelve tools in the comparison table, including D2, likec4, IcePanel, Excalidraw and Kroki.
- [ ] ADR tooling and Backstage are present.
- [ ] PlantUML licensing is correct.
- [ ] No unverifiable blanket date claim.
- [ ] Word count at or below 3,000.

## Do not

- Do not keep a practical exercise, reader outcomes or prerequisites. This is reference.
- Do not re-derive a rule stated earlier in the book. Cross-reference it.
