---
task_id: "CH-04-uml"
file: "manuscript/part-02-modelling-languages/04-uml.md"
part: "II"
phase: 2
current_words: 5346
target_words: 5800
grade: "B-"
passes: "Pass A, Pass B, Pass C, Rule 3"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-04-uml: UML

**File:** `manuscript/part-02-modelling-languages/04-uml.md`
**Now:** 5346 words, grade B-. **Target:** 5800 words.
**Run:** Pass A, Pass B, Pass C, Rule 3
**Part's exclusive job:** Teach the notation. Symbols, glyphs, arrowheads, markers, and how to draw one from a blank page.

## Verdict from the review

Technically the cleanest chapter in Part II. The component / interface / artefact / deployment-node separation is correct and carefully made, and the "less commonly used UML diagrams" table is the right way to handle scope.

It still fails the part's exclusive job: seven "How to read X notation" tables describe what elements *mean* and never what they *look like*. A reader cannot draw an association versus an aggregation versus a composition after reading this.

## What to fix

1. **Notation plate FIG-04-00** (see `GLOBAL-05`): the five relationship arrowheads (association, dependency, generalisation, aggregation, composition) drawn side by side with a one-line reading of each, plus multiplicity notation `1`, `0..1`, `*`, `1..*`, plus sequence-diagram synchronous / asynchronous / reply line styles.
2. Add a **scaffolded build**: walk the reader from a blank page to FIG-04-02 in numbered steps. Currently no exercise in the chapter requires the reader to draw anything.
3. Six ordinal mistakes at lines 343 to 353. Apply Rule 7.
4. Seven `X answers: **question**` openers. Reduce to at most two.
5. The deployment section overlaps Chapter 5's and Chapter 11's. Under the one-job-per-part contract **Chapter 4 keeps UML deployment in full** because it owns UML notation; Chapters 5 and 11 reduce to a cross-reference. Coordinate via `CROSS-FILE-QUEUE.md`.
6. The exercise asks the reader to choose three diagrams and state the question each answers, and the suggested answer lists them. Rewrite per Rule 5 so a defensible wrong answer exists.
7. Rule 12: first-person passage. Hook: a UML model that was over-detailed and what it cost.

## Definition of done

- [ ] FIG-04-00 notation plate exists and is referenced in prose.
- [ ] A numbered blank-page build for at least one diagram type.
- [ ] Zero ordinal mistake paragraphs; at most two `answers:` openers.
- [ ] Exercise has a defensible wrong answer.

## Do not

- Do not add the remaining seven UML diagram types in depth. The table is the right treatment.
- Do not remove the artefact-versus-component distinction. It is one of the chapter's genuine contributions.
