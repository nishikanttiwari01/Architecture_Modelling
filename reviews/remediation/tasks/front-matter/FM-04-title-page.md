---
task_id: "FM-04-title-page"
file: "manuscript/00-front-matter/title.md"
part: "Front matter"
phase: 1
current_words: 62
target_words: 200
grade: "D"
passes: "rewrite"
claimed_by: ""
claimed_at: ""
status: "open"
---

# FM-04-title-page: Finalise the title page

**File:** `manuscript/00-front-matter/title.md`
**Now:** 62 words, grade D. **Target:** 200 words.
**Run:** rewrite
**Part's exclusive job:** Front matter sells the book and tells the reader how to use it.

## Verdict from the review

Serviceable as a placeholder, but it ships `status: "Draft placeholder"`, which signals a manuscript not assembled for review. It also contains a curly apostrophe in "Beginner's".

More seriously, the title makes a promise the manuscript does not currently keep. The subtitle sells BIAN, and Part V contains zero named BIAN Service Domains.

## The subtitle now changes. This reverses the earlier instruction

The original version of this task said *"do not change the subtitle"*. That no longer holds. See `reviews/POSITIONING-RESEARCH-2026-08-09.md` section 5 and DEC-046.

The current subtitle is a notation list:

> UML, C4, BPMN, ArchiMate, Data Models, BIAN and Essential Architecture Techniques

**Breadth of notation coverage is a commodity claim.** It produces a 700-page book and it gives no reader a reason to prefer this one. A reader who wants C4 buys Brown's *The C4 Model*. A reader who wants ArchiMate buys Wierda. A reader who wants the framework buys Van Haren's BIAN text. Listing all three does not beat any of them.

Four things are genuinely unique to this manuscript and absent from every competitor:

1. **A governed, connected case study** running across every part, with controlled identifiers, a decision register and a coverage matrix. Reader reviews of the whole category name the absence of exactly this as the top complaint.
2. **Cross-artefact traceability**, worked in Chapter 12 (`T12-01` to `T12-08` carried across DFD, attack tree and control map) and in Part IV (`NEED` to `FR` to `QA` to `CON` to `ADR` to `VT`).
3. **A method for deciding what not to draw**, in Chapter 58's explicit exclusions with reasons.
4. **Banking depth** that a general architecture book cannot carry and a BIAN framework text does not attempt.

The notation coverage is the delivery mechanism. Those four are the product, and the subtitle should sell them.

### Criteria for the replacement

- It names the worked bank, or the fact that one bank is worked end to end.
- It promises **selection**, not just coverage: which diagram, and when not to draw one.
- It keeps BIAN discoverable, because the Practitioner certification audience searches for that word and `CH-49` is delivering the mappings that earn it.
- It does not enumerate six notations.
- No curly punctuation, no em dashes, British English, sentence case where the house style calls for it.

### Candidates, for the author to choose between

An agent may draft against the criteria but **must not settle the wording.** Which of these goes on a cover is a commercial judgement.

- `Choosing, Reading and Drawing the Right Diagram, Worked End to End on a Full-Service Bank`
- `How to Choose the Right Diagram, and What to Leave Out: one bank, modelled end to end with UML, C4, BPMN, ArchiMate and BIAN`
- `A Worked Bank Architecture: choosing, drawing and governing the models that matter`

### The open question above the subtitle

The main title still reads *A Practical Beginner's Handbook*. At 217,500 words that is roughly 700 pages, and the positioning research calls a 700-page beginner's handbook a category error. DEC-045 settles the length, not the word "Beginner's". **Raise this with the author when the subtitle is chosen; do not change the main title unilaterally.** Log it in `AUTHOR-INPUT-NEEDED.md`.

## What to fix

1. Fix the curly apostrophe. Straight quotes throughout, per `STYLE_GUIDE.md`.
2. Set `status: "Ready for Author Approval"` once the front matter is complete.
3. Add the author biography line and, if applicable, a series or edition line.
4. **Replace the subtitle** against the criteria above, using the author's chosen wording.
5. Add a copyright and rights placeholder block with the fields a publisher will need, so nothing is discovered late.
6. This task closes after `CH-49`, not before. The subtitle can only claim the case study and the BIAN mappings once `tasks/part-05/` has delivered them.

## Definition of done

- [ ] No curly quotes.
- [ ] Status is not 'Draft placeholder'.
- [ ] The subtitle sells the worked case study and the selection method, and does not enumerate notations.
- [ ] The author has chosen the wording; it is not an agent's draft.
- [ ] Subtitle claims match delivered content, verified against `CH-49`'s closed definition of done.
- [ ] The 'Beginner's Handbook' question has been put to the author and its answer recorded.

## Do not

- Do not invent an ISBN, publisher or edition.
- Do not settle the subtitle wording without the author.
- Do not drop the word BIAN. The certification audience searches for it.
