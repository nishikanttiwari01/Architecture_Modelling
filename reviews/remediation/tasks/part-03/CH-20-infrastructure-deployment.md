---
task_id: "CH-20-infrastructure-deployment"
file: "manuscript/part-03-diagram-selection/20-infrastructure-deployment.md"
part: "III"
phase: 2
current_words: 3364
target_words: 2200
grade: "D"
passes: "Pass A, Pass B, Pass C, Rule 7, Rule 8"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-20-infrastructure-deployment: Modelling Infrastructure and Deployment

**File:** `manuscript/part-03-diagram-selection/20-infrastructure-deployment.md`
**Now:** 3364 words, grade D. **Target:** 2200 words.
**Run:** Pass A, Pass B, Pass C, Rule 7, Rule 8
**Part's exclusive job:** A decision procedure per architecture need that can return "no". No re-teaching of notation.

## Verdict from the review

**Part III's survival depends on this.** You chose to fix in place rather than dissolve the part, so every chapter here must earn its 4,000 words by doing something Parts II and VI do not. That one thing is a **decision procedure that can return "no"**.

A decision procedure has named inputs, a rule, a stopping condition, and at least one alternative rejected with reasons. Chapter 57 has one: *"Step 0. Name the decision... If you cannot, stop and run discovery instead of drawing"* and *"Add at most two complementary views, each with a written reason, then stop."* Chapter 58 has one: *"Deliberately excluded. C4 component diagrams, because the container view plus the code answers that question with less drift."*

Part III currently refuses to have one, explicitly: *"The table is not a ranking"* (Ch 16), *"The table is not a ranking"* (Ch 17), *"The table is not a maturity ladder"* (Ch 18), *"There is more than one defensible selection"* (Ch 19). Ten chapters of taxonomy with the ranking explicitly refused is a menu with the prices removed.

Delete every one of those refusals and replace it with a rule.

---

**The clearest candidate in the book for deletion by merge**, and you have chosen to keep it. That means it must be reduced to the roughly 600 words that are genuinely its own and rebuilt around a decision.

The review's finding: "A shortened Chapter 11 with the same eight sections, the same seven sources, the same warnings and one fewer figure." Chapter 11 contains FIG-11-05, a worked Horizon Bank warm-standby resilience view; Chapter 20 describes that scenario in prose.

Its unique content is roughly: *"Two identical boxes do not prove availability if both share one database"*, and the replication-is-not-a-backup point, both of which Chapter 11 also makes.

Absent: serverless, edge, SLO and error budgets, cost, chaos engineering, IaC as authoritative source, **the 6 Rs of cloud migration** (which appear in Chapter 58 and in neither Chapter 20 nor Chapter 22), multi-region data residency, platform engineering.

**One asset to protect:** the exercise contains three planted faults, which makes it one of only two exercises in the book a reader can get wrong.

## What to fix

1. **Cut to 2,200 words.** Delete every section that Chapter 11 covers: the eight-section skeleton, the shared source list, the repeated warnings.
2. **Rebuild around one decision:** given an infrastructure question, at what level of physical detail should the view be drawn, and when do you stop adding detail? Named inputs, a rule, a stopping condition, a rejected alternative.
3. **Add the 6 Rs** (retain, rehost, replatform, refactor, replace, retire) as a disposition framework, and reconcile with Chapter 58, which already has a workload inventory with a disposition per application.
4. **Add** serverless and edge as modelled things; cost as an architectural dimension; multi-region data residency.
5. Delete the duplicated table header shared with Chapters 19, 21 and 22 (Rule 8).
6. **Keep the three-planted-fault exercise unchanged** and flag it in the task log as a reference model.
7. Rule 12: first-person passage. This chapter currently has zero uses of 'you'.

## Definition of done

- [ ] Word count at or below 2,200.
- [ ] Zero sections duplicating Chapter 11's eight-section skeleton.
- [ ] The 6 Rs are present and reconciled with Chapter 58.
- [ ] A decision procedure with a stopping condition.
- [ ] The planted-fault exercise survives.

## Do not

- Do not re-teach notation. Part II owns it.
- Do not add a cheat-sheet table that duplicates a Part II chapter's cheat sheet (Rule 8).
