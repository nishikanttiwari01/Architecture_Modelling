---
task_id: "CH-21-security-architecture"
file: "manuscript/part-03-diagram-selection/21-security-architecture.md"
part: "III"
phase: 2
current_words: 3072
target_words: 2000
grade: "D"
passes: "Pass A, Pass B, Pass C, Rule 7, Rule 8"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-21-security-architecture: Modelling Security Architecture

**File:** `manuscript/part-03-diagram-selection/21-security-architecture.md`
**Now:** 3072 words, grade D. **Target:** 2000 words.
**Run:** Pass A, Pass B, Pass C, Rule 7, Rule 8
**Part's exclusive job:** A decision procedure per architecture need that can return "no". No re-teaching of notation.

## Verdict from the review

**Part III's survival depends on this.** You chose to fix in place rather than dissolve the part, so every chapter here must earn its 4,000 words by doing something Parts II and VI do not. That one thing is a **decision procedure that can return "no"**.

A decision procedure has named inputs, a rule, a stopping condition, and at least one alternative rejected with reasons. Chapter 57 has one: *"Step 0. Name the decision... If you cannot, stop and run discovery instead of drawing"* and *"Add at most two complementary views, each with a written reason, then stop."* Chapter 58 has one: *"Deliberately excluded. C4 component diagrams, because the container view plus the code answers that question with less drift."*

Part III currently refuses to have one, explicitly: *"The table is not a ranking"* (Ch 16), *"The table is not a ranking"* (Ch 17), *"The table is not a maturity ladder"* (Ch 18), *"There is more than one defensible selection"* (Ch 19). Ten chapters of taxonomy with the ranking explicitly refused is a menu with the prices removed.

Delete every one of those refusals and replace it with a rule.

---

Same problem as Chapter 20, one level worse. Chapter 12 already contains a "choose the security view by the question" table **and** a fully worked eight-row control map with owners, evidence and residual questions. Chapter 21 restates the table and *describes* the map it does not build.

Absent: LINDDUN, MITRE ATT&CK, supply chain and SBOM, and a control placement view.

Unique content worth keeping: the three-way split of authentication, access authorisation, business approval and provider authorisation.

## What to fix

1. **Cut to 2,000 words.** Delete the selection table that duplicates Chapter 12's and every passage describing artefacts Chapter 12 builds.
2. **Rebuild around one decision:** which security view answers this question, and what evidence must it carry to be reviewable? Named inputs, rule, stopping condition, rejected alternative.
3. **Add a control placement view** as the chapter's own artefact, since Chapter 12 owns the control map. Where controls sit relative to trust boundaries is a distinct question and nobody else in the book answers it.
4. Keep the authentication / access authorisation / business approval / provider authorisation split.
5. LINDDUN, ATT&CK and SBOM go into Chapter 12 (see that task). Cross-reference from here.
6. Delete the duplicated table header shared with Chapters 19, 20 and 22 (Rule 8).
7. Zero uses of 'you' in this chapter. Rule 9.
8. Rule 12: first-person passage.

## Definition of done

- [ ] Word count at or below 2,000.
- [ ] A control placement view exists as this chapter's own artefact.
- [ ] Zero duplication of Chapter 12's selection table.
- [ ] A decision procedure with a stopping condition.

## Do not

- Do not re-teach notation. Part II owns it.
- Do not add a cheat-sheet table that duplicates a Part II chapter's cheat sheet (Rule 8).
