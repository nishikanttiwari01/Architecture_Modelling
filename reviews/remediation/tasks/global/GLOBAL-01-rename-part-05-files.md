---
task_id: "GLOBAL-01-rename-part-05-files"
file: "manuscript/part-05-bian-case-study/*.md"
part: "Global"
phase: 1
current_words: 0
target_words: 0
grade: "blocking"
passes: "none (mechanical)"
claimed_by: ""
claimed_at: ""
status: "open"
---

# GLOBAL-01-rename-part-05-files: Rename all 26 Part V files to match their titles

**File:** `manuscript/part-05-bian-case-study/*.md`
**Now:** 0 words, grade blocking. **Target:** 0 words.
**Run:** none (mechanical)
**Part's exclusive job:** Cross-cutting repository and manuscript integrity.

## Verdict from the review

23 of 26 Part V files carry a slug whose leading term does not appear in the chapter's own title. `39-cross-border-payment-scenario.md` contains "Lending and Credit". `42-corporate-cash-management-scenario.md` contains "Cards and Merchant Acquiring". `52-bian-governance.md` contains "Deployment, Security, Resilience, Observability and Operations".

Part V was redesigned from a scenario-driven case study into a domain-by-domain catalogue and the filenames were never migrated. All 63 table-of-contents links resolve and all labels match their targets, so nothing is technically broken, which is why this has survived. It is corrosive for build scripts, search, cross-references and anyone navigating by filename, and it is exactly the failure Chapters 59 and 60 condemn.

## What to fix

1. Build a rename map from each file's `title:` front matter field. Slug rule: lowercase, hyphenate, drop leading article, keep the chapter number prefix. Example: `44-wealth-securities-custody.md` becomes `44-wealth-investments-securities-custody.md`.
2. Write the map to `reviews/remediation/PART-05-RENAME-MAP.md` and commit it before renaming anything.
3. Use `git mv` so history follows the file.
4. Update every inbound reference: `manuscript/00-front-matter/table-of-contents.md`, `BOOK_PLAN.md`, `STATUS.md`, `DIAGRAM_REGISTER.md`, `SOURCE_REGISTER.md`, `DECISIONS.md`, `CHANGELOG.md`, `examples/horizon-bank/**`, `reviews/**`, and any in-chapter `](../part-05-bian-case-study/...)` links.
5. Run `python scripts/check-links.py` and `python scripts/check-structure.py`. Both must pass.
6. Record the rename as a single decision entry in `DECISIONS.md`.

## Definition of done

- [ ] All 26 filenames contain the leading noun of their own title.
- [ ] `check-links.py` reports zero broken links.
- [ ] `grep -rn 'scenario.md' manuscript/ reviews/ examples/` returns only genuine scenario references.
- [ ] The rename map file exists and matches the tree.

## Do not

- Do not change any chapter title to match a filename. The titles are correct; the filenames are wrong.
- Do not renumber chapters.
