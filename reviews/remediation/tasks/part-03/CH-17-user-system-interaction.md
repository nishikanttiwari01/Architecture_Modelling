---
task_id: "CH-17-user-system-interaction"
file: "manuscript/part-03-diagram-selection/17-user-system-interaction.md"
part: "III"
phase: 2
current_words: 4821
target_words: 3600
grade: "D+"
passes: "Pass A, Pass B, Pass C, Rule 7, Rule 8"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-17-user-system-interaction: Modelling User and System Interaction

**File:** `manuscript/part-03-diagram-selection/17-user-system-interaction.md`
**Now:** 4821 words, grade D+. **Target:** 3600 words.
**Run:** Pass A, Pass B, Pass C, Rule 7, Rule 8
**Part's exclusive job:** A decision procedure per architecture need that can return "no". No re-teaching of notation.

## Verdict from the review

**Part III's survival depends on this.** You chose to fix in place rather than dissolve the part, so every chapter here must earn its 4,000 words by doing something Parts II and VI do not. That one thing is a **decision procedure that can return "no"**.

A decision procedure has named inputs, a rule, a stopping condition, and at least one alternative rejected with reasons. Chapter 57 has one: *"Step 0. Name the decision... If you cannot, stop and run discovery instead of drawing"* and *"Add at most two complementary views, each with a written reason, then stop."* Chapter 58 has one: *"Deliberately excluded. C4 component diagrams, because the container view plus the code answers that question with less drift."*

Part III currently refuses to have one, explicitly: *"The table is not a ranking"* (Ch 16), *"The table is not a ranking"* (Ch 17), *"The table is not a maturity ladder"* (Ch 18), *"There is more than one defensible selection"* (Ch 19). Ten chapters of taxonomy with the ranking explicitly refused is a menu with the prices removed.

Delete every one of those refusals and replace it with a rule.

---

The one original move in Part III is here: UX artefacts placed inside an architecture selection frame. It is executed at brochure depth, with **a service blueprint that is not one** and no source behind any of the UX material.

## What to fix

1. **Fix the service blueprint.** A service blueprint has four lines: customer actions, frontstage, backstage, support processes, separated by the line of interaction, the line of visibility and the line of internal interaction. Draw all four or do not call it a blueprint.
2. **Source the UX material.** Journey maps, blueprints and screen flows currently have no citation. Add authoritative sources.
3. **Add an emotion or experience method** to the journey map treatment, since that is what distinguishes a journey map from a process model.
4. Delete the UML and C4 rows that return Chapter 4's and Chapter 5's material.
5. Build the decision procedure: journey map versus blueprint versus screen flow versus use case versus sequence, with a rule and a rejected alternative.
6. The exercise answers are contained in the questions ("Which actors and goals are inside the Customer Onboarding Platform scope?" answered by "Use a use case diagram for actor goals and platform scope"). Rule 5.
7. Zero uses of 'you' in this chapter. Rule 9.
8. Rule 12: first-person passage.

## Definition of done

- [ ] A real four-line service blueprint figure exists.
- [ ] UX artefacts have sources.
- [ ] A decision procedure with a rejected alternative.
- [ ] Exercise answers are not contained in the questions.
- [ ] Word count at or below 3,600.

## Do not

- Do not re-teach notation. Part II owns it.
- Do not add a cheat-sheet table that duplicates a Part II chapter's cheat sheet (Rule 8).
