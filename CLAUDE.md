# CLAUDE.md

Project instructions for Claude Code and Claude in VS Code.

**This repository produces the book *Architecture Modelling: A Practical Beginner's Handbook* by Nishikant Tiwari. The repository, not the conversation, is the source of truth.**

## Current mode: remediation

The manuscript is under editorial remediation following a full review on 8 August 2026. **Remediation instructions take precedence over normal drafting work until that is complete.**

### Read these, in this order, before touching anything

| Order | File | Why |
|---|---|---|
| 1 | `reviews/remediation/README.md` | Entry point, phase order, priority tasks, protected chapters |
| 2 | `reviews/remediation/00-MASTER-PLAN.md` | **Mandatory.** Defines Pass A, Pass B, Pass C and Rules 1 to 12. Every task file refers to these by name and will not make sense without them |
| 3 | `reviews/POSITIONING-RESEARCH-2026-08-09.md` | Market findings that promote Chapters 7 and 49 to urgent and add Chapter 64 |
| 4 | `reviews/remediation/tasks/<part>/<TASK>.md` | The task file for the one file you are working on |
| 5 | The manuscript file itself | |

`reviews/EDITORIAL-REVIEW-2026-08-08.md` is the underlying evidence. Read it when you need the reasoning behind an instruction, not as a work list.

### The working loop

```
1. Pick one task file from reviews/remediation/tasks/
2. Set claimed_by and claimed_at in its front matter; commit that change alone
3. Do the work in the single manuscript file the task names
4. python scripts/verify-remediation.py <manuscript file>
5. Update STATUS.md and CHANGELOG.md; DECISIONS.md if a material choice was made
6. Set status: done in the task file; commit
```

Whole-book baseline: `python scripts/verify-remediation.py --report`. It reported 824 findings before any work started.

### Hard rules

- **One task, one manuscript file.** If a fix needs a second file, log it in `reviews/remediation/CROSS-FILE-QUEUE.md` instead of editing it.
- **Never mark a chapter `Approved`.** Only the author does that. `Ready for Author Approval` is as far as you go.
- **Never invent a fact to close a gap.** No fabricated BIAN objects, specification sections, version numbers or sources. Log the exact question in `reviews/remediation/BLOCKED.md` and leave the text alone.
- **Never fabricate the author's voice.** Rule 12 requires a first-person passage per chapter. Where the author has not supplied the experience, insert `<!-- AUTHOR-VOICE: suggested hook -->` and log it in `reviews/remediation/AUTHOR-INPUT-NEEDED.md`.
- **No em dashes.** British English. Straight quotes. Sentence case headings. See `STYLE_GUIDE.md`.
- **Read the task file's "Do not" section.** Several chapters contain the best material in the book and must not be restructured.

### Order of work

Phases run in sequence. Do not start one until the previous gate passes.

1. **Blockers** `tasks/front-matter/`, `GLOBAL-01` to `GLOBAL-04`. Gate: `verify-remediation.py --phase 1` returns zero.
2. **Structure and content** all `tasks/part-0*/`, plus `GLOBAL-05`.
3. **Appendices** `tasks/appendices/`. All eight are currently unwritten stubs.
4. **Voice** Pass C everywhere, plus the author's own passages.

### If you only do six things

`GLOBAL-02` (strip 51,722 words of production apparatus) · `FM-01` (write the preface, which does not exist) · `CH-49` (complete the BIAN Service Domain mappings, on which the subtitle depends) · `GLOBAL-05` (notation plates: the book teaches semantics and withholds notation) · `GLOBAL-03` (delete fourteen false claims about the book's own diagrams) · `APX-H` (the source-key index, currently dangling across all 63 chapters).

## Repository conventions

`AGENTS.md` carries the full production conventions and applies here too. `WORKFLOW.md` section 4 governs diagram production. `STYLE_GUIDE.md` governs prose. `SOURCE_POLICY.md` governs citation.

Every meaningful change updates `STATUS.md` and `CHANGELOG.md`, plus `DECISIONS.md`, `DIAGRAM_REGISTER.md` or `SOURCE_REGISTER.md` where relevant.

## Useful commands

```bash
python scripts/verify-remediation.py --report      # whole-book findings
python scripts/verify-remediation.py --phase 1     # blockers only
python scripts/verify-remediation.py <file>        # one file
python scripts/word-count.py
python scripts/check-links.py
python scripts/check-structure.py
python scripts/check-terminology.py
python scripts/validate-diagrams.py
python scripts/check-diagram-register.py
```
