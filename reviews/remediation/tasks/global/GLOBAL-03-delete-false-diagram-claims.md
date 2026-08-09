---
task_id: "GLOBAL-03-delete-false-diagram-claims"
file: "manuscript/part-05-bian-case-study/*.md"
part: "Global"
phase: 1
current_words: 0
target_words: 0
grade: "blocking"
passes: "Rule 2"
claimed_by: ""
claimed_at: ""
status: "open"
---

# GLOBAL-03-delete-false-diagram-claims: Delete the false "no diagram source" statements

**File:** `manuscript/part-05-bian-case-study/*.md`
**Now:** 0 words, grade blocking. **Target:** 0 words.
**Run:** Rule 2
**Part's exclusive job:** Cross-cutting repository and manuscript integrity.

## Verdict from the review

Fourteen Part V chapters state "No new diagram source is created in this pass" or "No diagram source is created in this pass" while embedding two rendered SVG figures each. All 26 Part V diagram sources exist on disk in `diagrams/source/{drawio,plantuml,bpmn}/` and are registered in `DIAGRAM_REGISTER.md` at status Review.

Chapter 52's text says no diagram source exists three lines below `![Technology-neutral deployment, security and observability view](.../FIG-52-01-...svg)`.

This is a verifiably false statement repeated fourteen times in a book whose entire rhetorical strategy is that it does not claim what it cannot evidence. One reviewer who checks this stops believing every other gap claim in the manuscript.

## What to fix

1. Delete every occurrence. Do not soften, requalify or footnote it.
2. Delete the surrounding `## Deferred work` section in Chapters 45 to 52 and the `## Drafting notes` section in Chapter 44 (Pass A covers this, but these eight are the priority).
3. Where a Deferred work list named a genuine architectural gap that teaches something, move that single sentence into the body prose and apply **Rule 6** to it.
4. Audit every remaining claim the manuscript makes about its own production state and verify it against disk.

## Definition of done

- [ ] `grep -rn 'diagram source is created' manuscript/` returns nothing.
- [ ] `grep -rn 'Diagram production remains deferred\|diagram production is explicitly deferred' manuscript/` returns nothing.
- [ ] Every `- [x]` and `- [ ]` production claim in Part V has been checked against `DIAGRAM_REGISTER.md` and disk.

## Do not

- Do not replace these with a different disclaimer.
- Do not delete the figures.
