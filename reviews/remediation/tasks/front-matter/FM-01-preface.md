---
task_id: "FM-01-preface"
file: "manuscript/00-front-matter/preface.md"
part: "Front matter"
phase: 1
current_words: 98
target_words: 2200
grade: "F"
passes: "write from scratch, Pass C"
claimed_by: ""
claimed_at: ""
status: "open"
---

# FM-01-preface: Write the preface

**File:** `manuscript/00-front-matter/preface.md`
**Now:** 98 words, grade F. **Target:** 2200 words.
**Run:** write from scratch, Pass C
**Part's exclusive job:** Front matter sells the book and tells the reader how to use it.

## Verdict from the review

There is no preface. There are 98 words at `status: "Planned"` consisting of a bulleted list headed "Planned themes" and this closing line:

> Draft after the prototype chapter establishes the final voice.

Chapters 2 and 3 have been `Approved` since June 2026. The voice was established two months ago. That instruction is stale scaffolding shipping as book content.

For a 250,000-word handbook by an author most readers have never heard of, the preface is the entire commercial case. There is no author biography anywhere in the manuscript. An acquisitions editor stops on page one.

## What to fix

1. Write 1,800 to 2,500 words in the **first person**. This is the one place in the book where first person is mandatory rather than encouraged.
2. Open with a concrete scene, not a thesis. A specific meeting, a specific diagram that failed, a specific argument. The reader must meet a person in the first paragraph.
3. State the problem the book exists to solve: teams own collections of diagrams with no guidance on which to draw, and no single book teaches UML, C4, BPMN, ArchiMate, data modelling and decision modelling together and then says which one to reach for.
4. State who the book is for, in the negative as well as the positive. Name at least one reader it is not for.
5. State the author's credentials with particulars: years, domains, the kinds of estate worked on, what went wrong. Generic seniority claims are worse than none.
6. **Disclose the production method in the author's own words.** `DIAGRAM_REGISTER.md` names `Claude` as owner of seven Part VI figures and Chapter 14 contains the phrase 'this AI-assisted drafting'. A reviewer will find this. Say what was researched, drafted, verified and decided, and by whom. Own it plainly; do not bury it. Keep it to two or three paragraphs here and point forward to Chapter 64, which works the same material properly as a case study rather than as an apology. The preface admits it; Chapter 64 teaches from it.
7. State the book's method: question first, then audience, then abstraction, then notation. One paragraph.
8. Explain the two running examples and why there are two: the Simple Online Store for first exposure, Horizon Bank for a realistic estate.
9. Tell the reader how to practise while reading, and be specific about what they should have to hand.
10. Close with one honest limitation the book does not cover, named without hedging.

## Definition of done

- [ ] 1,800 to 2,500 words. `status: "Ready for Author Approval"`.
- [ ] First person throughout. At least three concrete particulars a reader could not have guessed.
- [ ] An author biography of at least 150 words.
- [ ] A plain statement of how the book was produced.
- [ ] No bullet list titled 'Planned themes'. No instruction addressed to the author.

## Do not

- **Do not draft the biography or the anecdotes.** These are the author's facts. Produce a scaffold with `<!-- AUTHOR: ... -->` markers naming exactly what is needed at each point, and log it in `AUTHOR-INPUT-NEEDED.md`.
- Do not write a preface that is a summary of the table of contents.
