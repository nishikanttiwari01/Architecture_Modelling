---
task_id: "CH-30-change-migration"
file: "manuscript/part-04-architecture-lifecycle/30-change-migration.md"
part: "IV"
phase: 2
current_words: 2575
target_words: 3200
grade: "D+"
passes: "Pass A, Pass B, Pass C, Rule 7, Rule 11"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-30-change-migration: Change and Migration

**File:** `manuscript/part-04-architecture-lifecycle/30-change-migration.md`
**Now:** 2575 words, grade D+. **Target:** 3200 words.
**Run:** Pass A, Pass B, Pass C, Rule 7, Rule 11
**Part's exclusive job:** Named methods that exist nowhere else in the book, tied to the NEED -> FR -> QA -> CON -> ADR -> VT spine.

## Verdict from the review

**Part IV's problem is that it re-indexes Parts II and III by lifecycle stage instead of adding method.** It is the shortest part in the book (18,310 words, 2,616 per chapter against 5,789 in Part II) and `how-to-use-this-book.md` recommends it to nobody.

The fix is not compression. It is **named methods that exist nowhere else in the book.** These are all currently absent from the entire 252,633-word manuscript:

| Concept | Occurrences book-wide |
|---|---|
| fitness function | **0** |
| evolutionary architecture | **0** |
| error budget | **0** |
| ISO/IEC 25010 | **0** |
| risk-storming | **0** |
| blameless postmortem | **0** |
| Conway's Law | **0** |
| utility tree / quality attribute workshop | **0** |
| Attribute-Driven Design | **0** |
| expand-contract | **0** |
| ATAM | 3, none in Part IV |
| TOGAF ADM | 7 files, **none in Part IV** |

**The spine.** Part IV's best idea is the ID-threaded worked example carried across five chapters: `NEED-25-01 -> FR-25-01 -> QA-25-01 -> CON-25-01 -> ADR-26-01 -> VT-25-01`. It is currently a paragraph per chapter. **Make it the spine of the whole part.** Every chapter picks the thread up where the last one left it and hands it on.

---

**Duplicates Chapter 22 at 85% the length.** Seven of nine section topics are the same, in the same order. The chapter's own prerequisite admits it: *"Chapter 22 explains how to choose transformation and migration views. This chapter uses those views to govern real change."*

**All migration patterns are compressed into one sentence:**

> Common migration patterns include phased movement, parallel operation, a single cutover, duplication with gradual traffic shift, and a strangler-style replacement around bounded capabilities.

That is the whole treatment. Strangler fig is not explained. Expand-contract is absent from the book. Blue-green and canary appear only in Part V. Dual-run is not named.

It cites `[OPEN-GROUP-ARCHIMATE-4]` "Used for implementation and migration concepts" and **Plateau, Work Package, Deliverable and Implementation Event appear zero times in the chapter.** The citation is decorative.

Genuinely new and good, roughly 600 words: data reconciliation control totals, the fallback-versus-rollback distinction, and decommissioning residue.

## What to fix

1. **Agree the split with Chapter 22 in `CROSS-FILE-QUEUE.md`: Chapter 22 owns the migration pattern catalogue; Chapter 30 owns governing a real cutover.** Then delete the pattern sentence from here and cross-reference.
2. **Build the cutover governance material that is genuinely this chapter's own:** go/no-go criteria with named thresholds; the rehearsal schedule; the reconciliation tolerance and who adjudicates a mismatch at 03:00; the communication plan; the decision rights during cutover; the fallback-versus-rollback distinction expanded with the point Chapter 53 makes well: *"Once an external payment has been accepted or settled, reversing the technical route cannot erase the business event."*
3. **Use the ArchiMate citation or drop it.** If Plateau and Work Package are the right vocabulary, use them and resolve the Chapter 7 / 22 / 58 contradiction about what ArchiMate 4 defines.
4. **Keep and expand** data reconciliation control totals and decommissioning residue.
5. **Carry the spine to its end.** `VT-25-01` is verified at cutover.
6. This is the only Part IV chapter using 'you', which marks a copy-paste seam. Standardise (Rule 9).
7. Rule 12: first-person passage. Hook: a cutover that was rolled back, or one that could not be.

## Definition of done

- [ ] Zero migration-pattern teaching; a cross-reference to Chapter 22 instead.
- [ ] Go/no-go criteria with named thresholds exist.
- [ ] Reconciliation tolerance and adjudication are specified.
- [ ] The ArchiMate citation is used or removed.
- [ ] The spine terminates here.

## Do not

- Do not re-index Parts II and III by stage. Cross-reference and move on.
- Do not add another 'this is a menu, not a compulsory document pack' disclaimer. Chapter 24 keeps the only one (Rule 7).
