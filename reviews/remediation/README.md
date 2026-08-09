# Remediation instructions

Everything needed to take *Architecture Modelling: A Practical Beginner's Handbook* from the state described in [`../EDITORIAL-REVIEW-2026-08-08.md`](../EDITORIAL-REVIEW-2026-08-08.md) to a publishable manuscript.

> **Read [`../POSITIONING-RESEARCH-2026-08-09.md`](../POSITIONING-RESEARCH-2026-08-09.md) first.** Outside-in market research completed after this plan was built. It promotes two chapters to urgent, adds one new chapter, gives `CH-49` an external target, and raises one decision on length and format that is still open.

## Start here

1. Read [`00-MASTER-PLAN.md`](00-MASTER-PLAN.md) completely. Every task file assumes it and refers to it by name (Pass A, Pass B, Pass C, Rule 1 to Rule 12).
2. Run the baseline: `python scripts/verify-remediation.py --report`. It currently reports **824 findings**.
3. Claim one task file from `tasks/`, set `claimed_by` and `claimed_at` in its front matter, commit that alone, then work.
4. Re-run the verifier on your file before closing the task: `python scripts/verify-remediation.py <path>`.

## The decisions this plan encodes

| Question | Decision |
|---|---|
| Delete Chapters 16, 20, 21, 28 and dissolve Part III? | **No. Fix in place.** Redundancy is resolved by giving each part an exclusive job, not by cutting chapters. |
| Part V has zero named BIAN Service Domains. Drop BIAN or do the work? | **Do the work.** BIAN stays in the title. `CH-49` is the task the subtitle depends on, and the BIAN Practitioner syllabus is now its completion checklist. |
| Split into two books, or hard-cut to 150,000 words? | **Neither. One volume at 217,500.** Author decision, 2026-08-09, recorded with its counter-argument as DEC-045. Do not reopen it in a task file. |
| What does the subtitle sell? | **The case study and the selection method, not the notation list.** DEC-046. `FM-04` reopened. |
| Add a chapter on AI-augmented systems? | **Yes.** `CH-64`, 5,000 words, funded from inside the 217,500 total. DEC-047. |
| Organisation | Master plan plus one task file per manuscript file, so agents can work in parallel. |

## Task index

| Group | Tasks | Phase | What it covers |
|---|---|---|---|
| [`tasks/global/`](tasks/global/) | 5 | 1-2 | Part V renames, apparatus strip, false diagram claims, source hygiene, notation plates |
| [`tasks/front-matter/`](tasks/front-matter/) | 4 | 1 | Preface, how-to-use, table of contents, title page |
| [`tasks/part-01/`](tasks/part-01/) | 3 | 2 | Fundamentals |
| [`tasks/part-02/`](tasks/part-02/) | 10 | 2 | Modelling languages |
| [`tasks/part-03/`](tasks/part-03/) | 10 | 2 | Diagram selection |
| [`tasks/part-04/`](tasks/part-04/) | 7 | 2 | Architecture lifecycle |
| [`tasks/part-05/`](tasks/part-05/) | 26 | 2 | BIAN case study |
| [`tasks/part-06/`](tasks/part-06/) | 8 | 2 | Practical reference, plus the new Chapter 64 |
| [`tasks/appendices/`](tasks/appendices/) | 8 | 3 | Quick references, glossary, source index |
| **Total** | **81** | | |

## Progress as at 2026-08-09

**Phase 1 is complete.** `python scripts/verify-remediation.py --phase 1` returns zero.

| | Findings | Manuscript words |
|---|---|---|
| Baseline, 2026-08-08 | 824 | 252,633 |
| Now | **122** | **about 231,600** |

Done: Pass A across all 63 chapters, `GLOBAL-01` renames, `GLOBAL-03` false diagram claims, Rule 1 production language, Rule 2, style, the preface skeleton, and Rule 12 markers in 59 chapters.

Two verifier changes were made and are documented in the source: Rule 1 does not apply to Chapters 61 and 63, whose subject is repository and tooling practice, and the Rule 5 production-approval pattern was narrowed so that business-domain approvals in a reader checklist no longer register as production gates.

What is left, by phase:

| Phase | Remaining | Nature of the work |
|---|---|---|
| 2 | Rule 5 checklist trimming (37), Rule 4 figure ordering (7), Rule 7 templates (7), Rule 8 shared headers (2), word budget (1) | Per-chapter judgement |
| 2 | `CH-07`, `CH-49`, `CH-64` and the Part V friction | The three lead tasks plus the case study. Some of it is blocked on facts, see `BLOCKED.md` |
| 3 | Eight appendices (8) | About 16,000 words, assembled by cutting from Part VI |
| 4 | Second-person density in 60 chapters, and the author's own passages | Prose rewriting, plus everything in `AUTHOR-INPUT-NEEDED.md` |

## The four phases

Work them in order. Do not start a phase until its predecessor's gate passes.

| Phase | Scope | Gate |
|---|---|---|
| **1 Blockers** | `tasks/front-matter/`, `GLOBAL-01` to `GLOBAL-04` | `verify-remediation.py --phase 1` returns zero |
| **2 Structure and content** | All `tasks/part-0*/`, `GLOBAL-05` | Every task file's definition of done passes; one-job-per-part contract holds |
| **3 Appendices** | `tasks/appendices/` | Eight appendices written; every source key resolves; Appendix A fits two pages |
| **4 Voice** | Pass C across everything, plus the author's own passages | 60+ first-person passages; `you` density met; Rule 7 budgets met |

## Highest-priority tasks

Two lists. The first decides whether the book is publishable at all. The second decides whether it is worth preferring to its competitors, and three of its items are time-limited.

### Publishable

1. **`GLOBAL-02`** strip the apparatus. 51,722 words, 20.5% of the manuscript, currently serve the author's workflow rather than the reader.
2. **`FM-01`** write the preface. There is none, and an acquisitions editor stops on page one.
3. **`CH-49`** complete the BIAN mappings. Zero named Service Domains in a 90,828-word BIAN case study. The subtitle depends on this task alone.
4. **`GLOBAL-05`** notation plates. The book teaches semantics and withholds notation. This is the central teaching failure.
5. **`GLOBAL-03`** delete the false diagram claims. Fourteen chapters assert something disprovable in one `ls`.
6. **`APX-H`** the glossary and source index. Bracketed source keys are used in all 63 chapters and resolve nowhere.

### Preferable, from [`../POSITIONING-RESEARCH-2026-08-09.md`](../POSITIONING-RESEARCH-2026-08-09.md)

7. **Horizon Bank's friction, across all 26 Part V task files.** Not clean-up. The governed, connected, worked case study is the one thing no competing title has, and reader reviews name its absence as the category's top complaint. Every Part V chapter needs a number with a unit, a deadline, a constraint that hurts, a decision that went the other way, or a thing that broke.
8. **`CH-07` ArchiMate, urgent.** *Time-limited.* The Open Group published ArchiMate 4 in April 2026 and Wierda is still at Edition 3.2, so there is no book teaching it. Rewritten against C260 this chapter is among the first published teaching material on the release. The window closes when Edition 4 ships.
9. **`CH-49` against the BIAN Practitioner syllabus.** *Time-limited.* The certification launched mid-2026, tests at Bloom Levels 1 and 2 only, and forbids self-study. The syllabus key-terms list is now this task's completion checklist. Bloom Level 3 is unoccupied.
10. **`CH-64` modelling AI-augmented systems.** New chapter. The highest-value single addition available, and the only chapter that dates the competition rather than the book.
11. **`FM-04` the subtitle.** Sell the case study and the selection method. "Covers six notations" is a commodity claim that produces length, not preference.

## Five tasks that need the author, not an agent

An agent must not fabricate these. Where they are needed, insert `<!-- AUTHOR-VOICE: ... -->` markers and log them in `AUTHOR-INPUT-NEEDED.md`.

- **The preface biography and anecdotes** (`FM-01`).
- **The 60+ first-person passages** (Rule 12). Where the author has not supplied the experience, mark and log it.
- **The production disclosure.** `DIAGRAM_REGISTER.md` names `Claude` as owner of seven figures and Chapter 14 contains "this AI-assisted drafting". A reviewer will find this. It should be answered in the author's own words in the preface, and then worked properly as section 6 of `CH-64`, where it stops being a disclosure and becomes a case study nobody else can write.
- **The final subtitle wording** (`FM-04`). An agent can supply candidates against the criteria. Which one goes on the cover is a commercial judgement.
- **Chapter 64's account of what the production process got wrong** (`CH-64`). The failures are the most credible content available to that chapter and only the author can vouch for them.

## Chapters that must not be damaged

The review found genuinely first-rate material. Each of these is protected by a "Do not" section in its task file.

| Chapter | What to protect |
|---|---|
| 58 Minimum diagram sets | The best chapter in the book. Eight contexts with explicit exclusions. Tighten and correct only. |
| 63 Repository practice | Second best. Identifier rules, status/state separation. Compress, do not restructure. |
| 12 Security modelling | The T12-01 to T12-08 traceability discipline and the control map. |
| 10 Domain and event modelling | The `PaymentPosted` catalogue entry and the runtime concerns table. |
| 11 Infrastructure | The cloud responsibility matrix and the three-physical-realisations device. |
| 35 Information architecture | The qualified system-of-record argument. |
| 46 Finance and accounting | The accounting-event table, the best page in Part V. |
| 55 Measures and coverage audit | The denominator discipline and the honest self-audit. |
| 32 How a bank works | The banking-day date taxonomy. |
| 40 Collateral and recovery | The collateral double-use rule and post-write-off recovery. |
| 53 Legacy modernisation | The coexistence taxonomy and the rollback paragraph. |

## Working files the agents maintain

| File | Purpose |
|---|---|
| `CROSS-FILE-QUEUE.md` | Changes that need a second manuscript file. Agents log rather than edit outside their task. |
| `BLOCKED.md` | Missing facts. Record the exact question; never write around a gap or invent a hedge. |
| `AUTHOR-INPUT-NEEDED.md` | Everything only the author can supply. |
| `PART-05-RENAME-MAP.md` | Produced by `GLOBAL-01`, committed before any rename. |
| `VERSION-CHECK.md` | Dated re-verification of every post-2025 specification version claim. |

## Word budget

One volume at 217,500 words, per DEC-045. Chapter 64 is funded from inside that total.

| Part | Now | Target |
|---|---|---|
| Front matter | 868 | 4,500 |
| I Fundamentals | 10,142 | 11,000 |
| II Modelling languages | 57,885 | 62,000 |
| III Diagram selection | 41,007 | 23,000 |
| IV Lifecycle | 18,310 | 24,000 |
| V BIAN case study | 90,828 | 58,000 |
| VI Practical reference, Chs 57-63 | 32,464 | 14,000 |
| VI Chapter 64, new | 0 | 5,000 |
| Appendices | 1,129 | 16,000 |
| **Total** | **252,633** | **217,500** |

Part II and Part IV grow. That is deliberate: Part II currently withholds the notation the reader bought the book for, and Part IV is missing every named method of the last twenty years.

Chapter 64 is paid for by Part III (3,000) and Chapters 57 to 63 (2,000), the two most redundant stretches of the book. Not by Part V, which already carries the largest cut in the plan and holds the differentiator.
