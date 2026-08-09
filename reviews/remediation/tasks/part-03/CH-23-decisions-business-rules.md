---
task_id: "CH-23-decisions-business-rules"
file: "manuscript/part-03-diagram-selection/23-decisions-business-rules.md"
part: "III"
phase: 2
current_words: 2921
target_words: 2600
grade: "C+"
passes: "Pass A, Pass B, Pass C, Rule 7, Rule 8"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-23-decisions-business-rules: Modelling Decisions and Business Rules

**File:** `manuscript/part-03-diagram-selection/23-decisions-business-rules.md`
**Now:** 2921 words, grade C+. **Target:** 2600 words.
**Run:** Pass A, Pass B, Pass C, Rule 7, Rule 8
**Part's exclusive job:** A decision procedure per architecture need that can return "no". No re-teaching of notation.

## Verdict from the review

**Part III's survival depends on this.** You chose to fix in place rather than dissolve the part, so every chapter here must earn its 4,000 words by doing something Parts II and VI do not. That one thing is a **decision procedure that can return "no"**.

A decision procedure has named inputs, a rule, a stopping condition, and at least one alternative rejected with reasons. Chapter 57 has one: *"Step 0. Name the decision... If you cannot, stop and run discovery instead of drawing"* and *"Add at most two complementary views, each with a written reason, then stop."* Chapter 58 has one: *"Deliberately excluded. C4 component diagrams, because the container view plus the code answers that question with less drift."*

Part III currently refuses to have one, explicitly: *"The table is not a ranking"* (Ch 16), *"The table is not a ranking"* (Ch 17), *"The table is not a maturity ladder"* (Ch 18), *"There is more than one defensible selection"* (Ch 19). Ten chapters of taxonomy with the ranking explicitly refused is a menu with the prices removed.

Delete every one of those refusals and replace it with a rule.

---

**The only chapter in Part III that builds its artefacts instead of describing them**, and correctly at that. Protect that behaviour; it is the standard the other nine should meet.

But roughly 70% of it is Chapter 9 restated, and it ignores model-based decisioning entirely. Also absent: SBVR; the Business Rules Manifesto; rules engine versus code as an architecture decision; decision latency and availability as architecture concerns.

## What to fix

1. **Cut the Chapter 9 restatement.** Chapter 9 owns DMN notation, hit policies, FEEL and decision-table anatomy. Chapter 23 owns the *architecture* question: where does the decision live, who owns it, how is it changed, and what does that cost at runtime.
2. **Add the boundary between deterministic and model-based decisioning**, which neither Chapter 9 nor Chapter 23 currently has and which is the live question in 2026.
3. **Add rules engine versus code as an architecture decision**, with a rule.
4. **Add decision latency and availability** as architecture concerns. A decision service on the payment path has a latency budget; the book never says so.
5. **Add** SBVR and the Business Rules Manifesto by name, and decision-table verification tooling.
6. **Keep the delivery table, the trade-off matrix and the ADR-versus-DMN time-scale distinction.** These are the chapter's contributions.
7. Rule 12: first-person passage.

## Definition of done

- [ ] Zero restatement of Chapter 9's DMN notation.
- [ ] Deterministic versus model-based decisioning has a position.
- [ ] Decision latency and availability are treated as architecture concerns.
- [ ] The artefact-building behaviour is preserved and extended.
- [ ] Word count at or below 2,600.

## Do not

- Do not re-teach notation. Part II owns it.
- Do not add a cheat-sheet table that duplicates a Part II chapter's cheat sheet (Rule 8).
