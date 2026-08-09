---
title: "Remediation master plan"
source_review: "reviews/EDITORIAL-REVIEW-2026-08-08.md"
positioning_research: "reviews/POSITIONING-RESEARCH-2026-08-09.md"
created: 2026-08-08
amended: 2026-08-09
strategy: "Fix in place. No chapter deletions. Redundancy resolved by differentiation, not by cutting."
bian_decision: "Complete real BIAN Service Domain mappings. BIAN stays in the title."
length_decision: "One volume at 217,500 words. Author decision, 2026-08-09. DEC-045."
---

# Remediation master plan

Read this file completely before opening any task file. Every task file in `tasks/` assumes you know the rules below and refers to them by name (Pass A, Pass B, Pass C, Rule 1 to Rule 12). Nothing in this plan is optional.

## What the positioning research changed

This plan was built from the editorial review, which was built from the manuscript. That is a closed loop: nothing in it asked what the best book on this subject would contain that this one never considered. [`../POSITIONING-RESEARCH-2026-08-09.md`](../POSITIONING-RESEARCH-2026-08-09.md) closed that gap on 2026-08-09 and five of its findings are now part of this plan. Read it before you claim a task.

| Finding | What it changes here |
|---|---|
| **The book's differentiator is the case study, not the notation list.** No competing title has a governed, connected worked example. Reader reviews of the whole category name its absence as the top complaint. | Horizon Bank's friction is the product. Every Part V task file now ranks it above every edit except naming the Service Domains. The subtitle changes to sell it (`FM-04`, DEC-046). |
| **No book teaches ArchiMate 4.** The Open Group published it in April 2026; Wierda is still at Edition 3.2. | `CH-07` is urgent, not queued. Rewritten against C260 it is among the first published teaching material on the release. The window closes when Wierda ships Edition 4. |
| **The BIAN Practitioner certification launched mid-2026** with a published syllabus, tested at Bloom Levels 1 and 2 only, and no self-study route. | `CH-49` has an external, checkable target: the syllabus key-terms list is its completion checklist and Part V matches the syllabus topic weighting. Bloom Level 3 is unoccupied and Part V can take it. |
| **The AI question is absent from the book, the review and this plan.** | New chapter and new task file, `CH-64`. Placed after Chapter 63 as the book's close. |
| **217,500 words is long for the stated audience.** | Considered and rejected. The author decided on 2026-08-09 to publish one volume at 217,500 rather than split into two books. Recorded with its counter-argument as DEC-045. Do not reopen it in a task file. |

Chapter 64's 5,000 words are absorbed inside the 217,500 total, not added to it. Section 7 carries the arithmetic.

## 0. Agent protocol

1. Claim exactly one task file at a time. Set `claimed_by` and `claimed_at` in its front matter, commit that change alone, then start work.
2. Work only inside the single manuscript file named in the task. If your fix requires editing a second manuscript file, stop and record the cross-file dependency in `reviews/remediation/CROSS-FILE-QUEUE.md` instead of editing it.
3. Never mark a chapter `Approved`. Only the author does that. You may move a chapter to `Ready for Author Approval`.
4. Update `STATUS.md`, `CHANGELOG.md`, and `DECISIONS.md` when a material choice was made. `WORKFLOW.md` section "Change discipline" still applies.
5. Run `python scripts/verify-remediation.py <file>` before you close a task. A task is not done until it passes.
6. If you cannot complete a fix because you lack a fact (a specification page, a BIAN object, a version number), do not write around it and do not invent a hedge. Record it in `reviews/remediation/BLOCKED.md` with the exact question that needs answering, and leave the original text untouched.

## 1. The single most important rule

**The manuscript currently defends itself against a hypothetical reviewer. It must instead teach a reader.**

Every one of the 22 problems in the editorial review is a symptom of that one substitution. When you are unsure what to do, ask: does this sentence help someone build a model tomorrow morning? If not, cut it or replace it.

## 2. One job per part

The book says several things three times because no part has an exclusive job. From now on each part has exactly one, and no part may do another part's job. This is how redundancy gets fixed without deleting chapters.

| Part | Exclusive job | Forbidden |
|---|---|---|
| **I Fundamentals** (1-3) | Vocabulary, and how to *read* a diagram. | Teaching any specific notation. Diagram quality rules (those belong to Ch 59). Mistake catalogues (Ch 60). |
| **II Modelling languages** (4-13) | **Teach the notation.** Symbols, glyphs, arrowheads, markers, layout, and how to draw one from a blank page. | Selection tables comparing this notation with others beyond a single closing cross-reference. Repeating another chapter's deployment or DFD material. |
| **III Diagram selection** (14-23) | **A decision procedure per architecture need that can return "no".** Named inputs, a rule, a stopping condition, and a rejected alternative with reasons. | Re-teaching notation from Part II. Re-listing what a notation contains. Cheat-sheet tables that duplicate a Part II chapter's cheat sheet. |
| **IV Lifecycle** (24-30) | **Named methods that exist nowhere else in the book**, tied to the `NEED -> FR -> QA -> CON -> ADR -> VT` traceability spine. | Re-indexing Parts II and III by stage. Repeating Ch 22's migration sections or Ch 62's review machinery. |
| **V BIAN case study** (31-56) | **One bank, worked, with real BIAN Service Domains named and mapped.** | Generic architecture advice already given in Parts I to IV. "Pending" as a substitute for content. |
| **VI Practical reference** (57-63) | **Lookup form only.** Tables, matrices, decision trees, checklists. Scannable at a desk. | Teaching apparatus: reader outcomes, practical exercises, model answers, prerequisites. Restating any Part I to III argument in fresh prose. |
| **Appendices A-H** | **One-page notation lookups and the glossary/source index.** Assembled by *cutting from* Part VI, not by writing new prose. | Anything that is not tabular or diagrammatic. |

When a task file says "this collides with Chapter N", apply this table. The chapter whose *exclusive job* covers the material keeps it in full; the other chapter reduces to one sentence and a cross-reference in the form `See Chapter N.`

## 3. Standard passes

Every task file tells you which passes to run. Do not run a pass that has not been assigned.

### Pass A: strip the production apparatus

Delete these `##` sections wherever they appear in a manuscript chapter. They serve the author's workflow, not the reader.

- `## Chapter purpose`. Fold its single sentence into the chapter's opening paragraph, then delete the heading.
- `## Reader outcomes`. Delete entirely. If a chapter genuinely needs to state a promise, it goes in one sentence of the opening paragraph, in the second person.
- `## Prerequisites and dependencies`. Reduce to a single italic line under the chapter title: `*Assumes Chapters 2 and 3.*` Delete anything about repository state.
- `## Required models and artefacts`. Delete entirely. The figures appear where they appear; a manifest of them is a build artefact.
- `## Worked examples` (the stub list of example names). Delete entirely. The worked examples are in the body.
- `## Source requirements`. Delete entirely. Sources belong in `## References` and in-text source keys.
- `## Drafting notes`. Delete entirely.
- `## Deferred work`. Delete entirely. See Rule 6 for what replaces it.
- `## Planned chapter structure`. Delete entirely.
- `## Completion checklist`. Delete entirely.

Keep, but rewrite per Rule 5: `## Key takeaways`, `## Practical exercise`, `## Review checklist`, `## References and further reading`.

Expected saving: 300 to 700 words per chapter, about 22,000 words across the book.

### Pass B: de-template the prose

Apply Rules 7 to 11 below. This is the pass that stops a reader detecting the formula by Chapter 6.

### Pass C: put the author in the chapter

Apply Rule 12. Minimum one first-person passage per chapter.

## 4. The twelve rules

### Rule 1: no production language in reader-facing text

Search each file for these and remove every hit:

```
registered | register | repository | drafting pass | this pass | author-approved
author approval | specification-first | deferred pending | word-count check
terminology check | link check | diagram-register | STATUS.md | CHANGELOG.md
Codex | Claude | AI-assisted | retired planned figure | replaces the former
```

The reader does not have this repository and cannot action any of it.

### Rule 2: no false statements about the book's own production

Fourteen Part V chapters say "No new diagram source is created in this pass" while embedding two rendered SVG figures. All 26 sources exist on disk at status Review. Delete every instance. Do not soften it. Delete it.

### Rule 3: figures must show the notation the chapter teaches

A chapter that teaches BPMN gateways must show the X, +, O and pentagon markers. A chapter that teaches ArchiMate must show element glyphs and relationship arrowheads. A chapter that teaches ERDs must show crow's foot.

Where a figure does not do this, the task file will say so. Add a dedicated **notation plate**: one figure whose only job is to display the symbol set, captioned `Figure FIG-NN-00. <Notation> symbol reference.` It is not an example. It is a key. Follow `WORKFLOW.md` section 4 for the diagram workflow, including the specification step.

### Rule 4: every chapter's figures must be numbered in the order they appear

Chapter 5 currently runs 01, 02, 03, 06, 04, 05, 07, 08. Chapter 12 has a gap at 12-03 because a figure was cancelled. Renumber so the sequence is contiguous and ascending, and update `DIAGRAM_REGISTER.md`, the source filenames, and every cross-reference.

### Rule 5: rewrite the four surviving end sections

- **`## Key takeaways`**. Maximum 6 bullets. Each must be a claim a reader could disagree with, not a restatement of a heading.
- **`## Practical exercise`**. The answer must not be contained in the question. Test: if the exercise asks "Which systems participate in onboarding?" and the answer is "Use a system landscape", it fails. Rewrite so the reader must choose between two defensible options, or must find a planted fault. Chapters 19 and 20 already do this correctly; copy their shape.
- **`## Review checklist`**. Must be a **reader self-test on their own model**, never a production gate. Delete every item mentioning registration, approval, word count, terminology checks, figure status, or repository state. Every surviving item must start with a noun the reader controls: `The boundary is explicit.` not `Required sources and diagrams are registered.`
- **`## References and further reading`**. Every source key listed here must be cited at least once in the chapter body. Five sources are currently decorative (`[STRUCTURIZR-C4]`, `[C4-PLANTUML-2.9.0]`, `[DAMA-DMBOK2-2017]`, `[OWASP-ASVS-5.0.0]`, `[INFRA-DIAGRAM-TOOL-GUIDANCE-2026]`). Either use them in the body or remove them. Delete the boilerplate sentence about `research/` folders and `SOURCE_REGISTER.md`.

### Rule 6: replace "pending" with either the fact or a dated commitment

The manuscript uses "pending", "remains a gap", "deferred", "not yet specified" as content. It is not content.

For each instance, do one of three things, in this order of preference:

1. **Find the fact and state it.** Most instances are answerable in under an hour: BIAN Service Domain names, ISO 20022 message identifiers, charge-bearer codes, chargeback windows, day-count conventions.
2. **Specify it, because Horizon Bank is fictional.** A fictional bank cannot have a fabricated RTO, because every number about it is chosen. Choose one, label it `Illustrative`, and then show the reader what follows from it. This is the entire point of a case study. Applies to: RTO, RPO, SLO, impact tolerance, volumes, latency budgets, cut-off times, wave sizes, team sizes, timelines.
3. **Only if neither is possible**, cut the topic from the chapter. Do not write a paragraph about not having written a paragraph.

There is exactly one legitimate use of a stated gap: when the *absence itself is the lesson*, for example "Horizon Bank has no governed goods or vessel screening responsibility, which is why it cannot issue this letter of credit safely." Keep those. They are rare.

**Option 2 is not a concession. It is the book's competitive position.** The single most common complaint about every competing architecture title is the absence of a running case study that is actually worked through. This manuscript has one and currently withholds every number, deadline, failure and constraint that would make it usable. Each time you specify one you are not patching a gap, you are building the thing the reader cannot get anywhere else. Rank this work accordingly: in Part V it sits above every other edit except naming the Service Domains.

### Rule 7: kill the four sentence templates

| Template | Current count | Target |
|---|---|---|
| `X answers: **question?**` opening a section | 188 | 20 or fewer, and never twice in one chapter |
| `The first mistake is / The second mistake is...` | 124 | 0. Convert to prose with one concrete example each, or to a table. |
| `is not a` as the defining move | 137 | 60 or fewer. Say what a thing **is** first; use the negation only to correct a specific, named confusion. |
| Sentence-initial `Do not` | 64 | 25 or fewer |

Also remove these repeated formulations wherever they appear more than once in the book:

- "Choose the smallest view that answers the question" (currently in 9 of 10 Part III chapters plus Ch 57). Keep it once, in Chapter 57.
- "not automatically one deployable service" and variants (5 times across Chs 26, 27, 28). Keep once, in Chapter 5.
- "a menu, not a compulsory document pack" and variants (5 consecutive Part IV chapters). Keep once, in Chapter 24.
- "The rule is" opening a section (7 times in Ch 59). Vary or drop.
- "A strong answer... A weak answer..." (7 times in Part VI). Part VI loses its exercises entirely under Pass A, so this resolves itself.

### Rule 8: no duplicated table headers across chapters

These headers currently appear identically in multiple chapters:

- `Architecture question | Start with | Useful elements | Main audience | Common companion`. Chs 19, 20, 21, 22
- `View | Main question | Best audience | Best time to use | Common mistake`. Chs 16, 17, 18
- `Diagram | Main question | Typical audience | Use when | Avoid when`. Ch 4 and several others

Where two chapters need a comparison table on overlapping material, the chapter that owns the job under section 2 keeps the table; the other links to it.

### Rule 9: standardise on the second person

48 chapters say "By the end of this chapter, **the reader** should be able to". 15 say "**you**". Under Pass A the reader-outcomes section disappears, but the same seam runs through the body text. Standardise on "you" throughout. Target: "you" appearing at least once per 400 words, against the current once per 2,178.

### Rule 10: remove metadata paragraphs from the running prose

Chapters 9 to 13 contain bare `Accessibility text:` and `Limitation:` paragraphs interleaved with body text. Chapters 4 to 8 do not. Move alt text into the figure's `![...]` alt attribute and into `DIAGRAM_REGISTER.md`. Move limitations into the figure caption, which already has a convention for them in `STYLE_GUIDE.md`.

### Rule 11: fix the hedging

Halve it. The test for a hedge is whether removing it changes what a reader would do. "It is an objective, not a guarantee" changes nothing and goes. "Gateway API is recommended for new designs; the Ingress API is frozen but is not being removed" is a precise, load-bearing qualification and stays.

Never retract a claim in the clause immediately after making it. If the claim needs a caveat, give the caveat its own sentence and make it specific.

### Rule 12: the author must appear

Across 252,633 words there are five instances of "I" and zero of "my". This is the difference between this book and its competition.

Each chapter gains **at least one first-person passage of 60 to 150 words**. It must contain a concrete particular: a project, a system, an argument, a review that went wrong, a decision the author now thinks was mistaken. Anonymise the client, never the detail.

Two passages already in the manuscript show the target register:

> That crudeness cuts both ways: this very paragraph had to be reworded because describing the banned claim tripped the rule that bans it. (Ch 63)

> Relationship labels reach 2 only after the last four connectors are labelled, which took longer than everything else, because two of them turned out to represent relationships nobody could name. (Ch 59)

Where the author has not supplied the anecdote, **do not invent one.** Insert the marker `<!-- AUTHOR-VOICE: needed here. Suggested hook: ... -->` with a specific suggestion of what experience would fit, and log it in `reviews/remediation/AUTHOR-INPUT-NEEDED.md`. This is the one category of work an agent must not fake.

Related: the preface must state how the book was produced. `DIAGRAM_REGISTER.md` names `Claude` as owner of seven figures and Chapter 14 contains the phrase "this AI-assisted drafting". Get ahead of it in the author's own words rather than leaving it for a reviewer to find.

## 5. House conventions that still apply

From `STYLE_GUIDE.md`, unchanged and non-negotiable:

- British English. `modelling`, `organisation`, `authorisation`, `licence` as a noun.
- **No em dashes.** Currently zero in the manuscript. Keep it that way.
- Straight quotes, not curly. There are 36 curly marks to fix, including in `title.md`.
- Sentence case headings.
- Two to five sentences per paragraph, one idea each.
- Figure captions state what the figure communicates and its essential limitation.
- Fenced code blocks carry a language identifier.

## 6. Phases and gates

Work the phases in order. Do not start a phase until the previous gate passes.

### Phase 1: blockers (all of `tasks/front-matter/`, plus `GLOBAL-01` to `GLOBAL-05`)

Gate: `python scripts/verify-remediation.py --phase 1` returns zero findings, and the manuscript contains no production apparatus, no false diagram claims, and a written preface.

### Phase 2: structure and content (all `tasks/part-0*/`)

Take these three first, ahead of the rest of the phase. Each has a reason outside the manuscript.

1. **`CH-07`**, because no ArchiMate 4 book exists and the window closes when Wierda ships Edition 4.
2. **`CH-49`**, because the BIAN Practitioner syllabus is now an external completion checklist and Bloom Level 3 is unoccupied.
3. **`CH-64`**, because it is new writing that nothing else depends on, and the longer the book takes the more it dates without it.

Gate: every chapter passes its own task-file definition of done; no two chapters carry the same table header; the one-job-per-part contract holds; every Part V chapter carries at least one piece of Horizon Bank friction.

### Phase 3: appendices (all `tasks/appendices/`)

Gate: all eight appendices contain real content, every bracketed source key in the book resolves in Appendix H, and Appendix A fits on two pages.

### Phase 4: voice (Pass C across every file, plus the author's own passages)

Gate: at least 60 first-person passages exist, `you` density is at or above once per 400 words, and the four sentence templates are within the Rule 7 targets.

## 7. Word budget

The total is fixed at 217,500 by DEC-045. Chapter 64 is funded from inside it, not added to it.

| Part | Now | Target | Change |
|---|---|---|---|
| Front matter | 868 | 4,500 | +3,632 |
| I Fundamentals | 10,142 | 11,000 | +858 |
| II Modelling languages | 57,885 | 62,000 | +4,115 (notation plates and worked builds, minus apparatus) |
| III Diagram selection | 41,007 | 23,000 | -18,007 |
| IV Lifecycle | 18,310 | 24,000 | +5,690 (named methods that are currently absent) |
| V BIAN case study | 90,828 | 58,000 | -32,828 |
| VI Practical reference, Chs 57-63 | 32,464 | 14,000 | -18,464 |
| VI Chapter 64, new | 0 | 5,000 | +5,000 |
| Appendices | 1,129 | 16,000 | +14,871 |
| **Total** | **252,633** | **217,500** | **-35,133** |

Part II grows. That is deliberate: it is the part that currently withholds the thing the reader bought the book for.

Chapter 64's 5,000 words come from Part III (3,000) and Chapters 57 to 63 (2,000), which the editorial review and the positioning research independently identify as the two most redundant stretches of the book. Part III re-teaches Part II's notation; Part VI loses its exercise apparatus entirely under Pass A. Neither cut removes a reader-facing capability. **Do not fund Chapter 64 out of Part V.** Part V is already the largest single cut in the plan and it carries the book's differentiator.

## 8. Task index

| Group | Files | Location |
|---|---|---|
| Global | 5 | `tasks/global/` |
| Front matter | 4 | `tasks/front-matter/` |
| Part I | 3 | `tasks/part-01/` |
| Part II | 10 | `tasks/part-02/` |
| Part III | 10 | `tasks/part-03/` |
| Part IV | 7 | `tasks/part-04/` |
| Part V | 26 | `tasks/part-05/` |
| Part VI | 8 | `tasks/part-06/` (includes `CH-64`, new) |
| Appendices | 8 | `tasks/appendices/` |
| **Total** | **81** | |
