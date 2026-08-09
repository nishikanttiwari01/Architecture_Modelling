---
task_id: "GLOBAL-04-source-and-register-hygiene"
file: "SOURCE_REGISTER.md, DECISIONS.md, DIAGRAM_REGISTER.md, STATUS.md"
part: "Global"
phase: 1
current_words: 0
target_words: 0
grade: "blocking"
passes: "none"
claimed_by: ""
claimed_at: ""
status: "open"
---

# GLOBAL-04-source-and-register-hygiene: Fix citation and register integrity defects

**File:** `SOURCE_REGISTER.md, DECISIONS.md, DIAGRAM_REGISTER.md, STATUS.md`
**Now:** 0 words, grade blocking. **Target:** 0 words.
**Run:** none
**Part's exclusive job:** Cross-cutting repository and manuscript integrity.

## Verdict from the review

A reviewer who checks two citations and finds them unused stops trusting the rest of the bibliography.

## What to fix

1. **Five decorative sources.** `[STRUCTURIZR-C4]` and `[C4-PLANTUML-2.9.0]` (Ch 5), `[DAMA-DMBOK2-2017]` (Ch 8), `[OWASP-ASVS-5.0.0]` (Ch 12), `[INFRA-DIAGRAM-TOOL-GUIDANCE-2026]` (Ch 11) appear only in Source requirements and References with zero in-text use. Either cite them in the body or remove them.
2. **Under-used citations.** `[SCHNEIER-ATTACK-TREES-1999]` is cited for AND/OR semantics while its actual contribution, valuing leaf nodes to compare attack paths, is dropped. `[OWASP-THREAT-MODELLING-2026]` is cited by a chapter that omits STRIDE-per-element. Use what you cite.
3. **Duplicate decision key.** `DECISIONS.md` contains two different `DEC-029` entries: line 308 'Scope Chapter 21 as security architecture view selection' and line 532 'Separate deposit servicing from the complete credit lifecycle'. Chapter 38 cites the ambiguous ID. Renumber the second and fix the citation.
4. **BIAN source fragmentation.** BIAN Service Landscape 14.0 is registered under four source IDs with two conflicting dates (February versus 13 March 2026). Drafting-batch suffixes leak into printed citations as `[BIAN-SERVICE-LANDSCAPE-14-PV45-48]` and `[BIAN-14-MAPPING-PV49-52]`. Consolidate to one key, resolve the date against the BIAN publication itself, and strip batch suffixes from all in-text citations.
5. **SEI reference.** Cited with two different URLs across Chapters 25/26 and 28, and it is a 2013 webinar slide deck. Replace with Bass, Clements and Kazman, *Software Architecture in Practice*, 4th edition, 2021, which is where the six-part quality attribute scenario actually lives.
6. **NIST SP 800-34r1 (2010)** is used in two chapters as the authority for RTO and RPO. Keep it only as a historical reference and add a current source.
7. **STATUS.md** misreports Appendix H as 'In progress'. It is an untouched stub identical to the other seven.
8. **Four Part VI chapters** (57, 59, 60, 61) declare 'produces no figure' and then embed and register one. `STATUS.md` repeats the error.
9. **PlantUML licensing** is stated flatly as GPLv3+ in Chapter 61 and in its volatile-facts table. PlantUML ships under several licences depending on distribution (GPL, LGPL, ASL, EPL, MIT). Correct it.
10. **Re-verify every post-2025 version claim** immediately before press: ArchiMate 4 (27 April 2026), Archi 5.9.0, Camunda Desktop Modeler 5.49.0, AsyncAPI 3.1.0, BIAN Service Landscape 14.0, SysML 2.0, DMN 1.5.

## Definition of done

- [ ] Every source key in every `## References` section is cited at least once in that chapter's body.
- [ ] No duplicate keys in `DECISIONS.md`.
- [ ] One BIAN Service Landscape source key with one date, no batch suffixes.
- [ ] `STATUS.md` matches disk for every file.
- [ ] A dated version-verification table exists at `reviews/remediation/VERSION-CHECK.md`.

## Do not

- Do not remove a source merely because it is old. Remove it if it is unused, or use it.
