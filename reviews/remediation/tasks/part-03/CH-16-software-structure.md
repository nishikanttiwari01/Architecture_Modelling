---
task_id: "CH-16-software-structure"
file: "manuscript/part-03-diagram-selection/16-software-structure.md"
part: "III"
phase: 2
current_words: 4700
target_words: 3200
grade: "D+"
passes: "Pass A, Pass B, Pass C, Rule 7, Rule 8"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-16-software-structure: Modelling Software Structure

**File:** `manuscript/part-03-diagram-selection/16-software-structure.md`
**Now:** 4700 words, grade D+. **Target:** 3200 words.
**Run:** Pass A, Pass B, Pass C, Rule 7, Rule 8
**Part's exclusive job:** A decision procedure per architecture need that can return "no". No re-teaching of notation.

## Verdict from the review

**Part III's survival depends on this.** You chose to fix in place rather than dissolve the part, so every chapter here must earn its 4,000 words by doing something Parts II and VI do not. That one thing is a **decision procedure that can return "no"**.

A decision procedure has named inputs, a rule, a stopping condition, and at least one alternative rejected with reasons. Chapter 57 has one: *"Step 0. Name the decision... If you cannot, stop and run discovery instead of drawing"* and *"Add at most two complementary views, each with a written reason, then stop."* Chapter 58 has one: *"Deliberately excluded. C4 component diagrams, because the container view plus the code answers that question with less drift."*

Part III currently refuses to have one, explicitly: *"The table is not a ranking"* (Ch 16), *"The table is not a ranking"* (Ch 17), *"The table is not a maturity ladder"* (Ch 18), *"There is more than one defensible selection"* (Ch 19). Ten chapters of taxonomy with the ranking explicitly refused is a menu with the prices removed.

Delete every one of those refusals and replace it with a rule.

---

**One of the three weakest chapters in the book.** The review's verdict: "Chapter 5's cheat sheet, re-tabulated with three UML rows bolted on, and less decisive than either of the two later chapters that cover the same ground."

Its only novel row is dependency views, and that is undeveloped.

**"Bounded context" appears zero times in the whole of Part III**, despite Chapter 58 making a bounded-context map the *first artefact* of its microservices diagram set. Also absent: monolith versus services as a modelled decision; ports and adapters; layering and onion; the modular monolith; arc42. The chapter's only nod to service granularity is a caution with no guidance on how to decide.

Chapter 60 states the arrow-labelling point better than this chapter does: *"Boxes joined by plain lines, with nothing to say what flows or who initiates. A label reading 'uses' is the same defect wearing a coat."*

## What to fix

1. **This chapter must be rebuilt around a decision, not a taxonomy.** The decision is: how do I decide where the software boundaries go, and which view shows that decision? Everything else is subordinate.
2. **Develop the dependency-view material**, which is the chapter's only unique asset. Include a dependency structure matrix with a real example, and a rule for when a dependency view beats a container view.
3. **Add bounded contexts and context maps**, and connect them to Chapter 58's microservices set and Chapter 10's DDD material.
4. **Add** monolith versus services as a modelled decision; ports and adapters; layering and onion; the modular monolith; ADRs for structural choices.
5. **Add Conway's Law**, which appears zero times in the manuscript, and how a structure view changes when the team structure changes.
6. Delete the cheat-sheet table that duplicates Chapter 5's (Rule 8), and the section heading 'Start with the architecture question', which Chapter 57 also uses verbatim.
7. Cut to 3,200 words. Everything removed is Chapter 5's material returning.
8. Rule 12: first-person passage. Hook: a boundary drawn around a team rather than a domain.

## Definition of done

- [ ] Bounded contexts, context maps and Conway's Law are present.
- [ ] A dependency structure matrix with a real example exists.
- [ ] A decision procedure for boundary placement with a rejected alternative.
- [ ] Zero duplication of Chapter 5's cheat sheet.
- [ ] Word count at or below 3,200.

## Do not

- Do not re-teach notation. Part II owns it.
- Do not add a cheat-sheet table that duplicates a Part II chapter's cheat sheet (Rule 8).
