---
task_id: "CH-18-integration-runtime-behaviour"
file: "manuscript/part-03-diagram-selection/18-integration-runtime-behaviour.md"
part: "III"
phase: 2
current_words: 4819
target_words: 4200
grade: "C"
passes: "Pass A, Pass B, Pass C, Rule 7, Rule 8"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-18-integration-runtime-behaviour: Modelling Integration and Runtime Behaviour

**File:** `manuscript/part-03-diagram-selection/18-integration-runtime-behaviour.md`
**Now:** 4819 words, grade C. **Target:** 4200 words.
**Run:** Pass A, Pass B, Pass C, Rule 7, Rule 8
**Part's exclusive job:** A decision procedure per architecture need that can return "no". No re-teaching of notation.

## Verdict from the review

**Part III's survival depends on this.** You chose to fix in place rather than dissolve the part, so every chapter here must earn its 4,000 words by doing something Parts II and VI do not. That one thing is a **decision procedure that can return "no"**.

A decision procedure has named inputs, a rule, a stopping condition, and at least one alternative rejected with reasons. Chapter 57 has one: *"Step 0. Name the decision... If you cannot, stop and run discovery instead of drawing"* and *"Add at most two complementary views, each with a written reason, then stop."* Chapter 58 has one: *"Deliberately excluded. C4 component diagrams, because the container view plus the code answers that question with less drift."*

Part III currently refuses to have one, explicitly: *"The table is not a ranking"* (Ch 16), *"The table is not a ranking"* (Ch 17), *"The table is not a maturity ladder"* (Ch 18), *"There is more than one defensible selection"* (Ch 19). Ten chapters of taxonomy with the ranking explicitly refused is a menu with the prices removed.

Delete every one of those refusals and replace it with a rule.

---

Contains Part III's three best artefacts and its best single paragraph. The **error and retry view as a first-class artefact** is a genuine contribution, with a concrete checklist (timeout and retry limits, idempotency keys, dead-letter queues, manual repair paths, customer-visible status, alerting and ownership) and the closing line *"'Handle errors' is not a design."* Keep all of it.

And then it omits **every named integration pattern of the last twenty years**: no Enterprise Integration Patterns, no saga or compensation, no circuit breaker, no delivery-semantics vocabulary. Also absent: REST versus gRPC versus GraphQL; webhooks versus polling; API gateway and backend-for-frontend; schema evolution and compatibility rules for events; consumer-driven contract testing.

Worst of all, **there is no rule for choosing the integration style**, which is the question the chapter's own title asks.

## What to fix

1. **Add a rule for synchronous versus asynchronous**, with named inputs (coupling tolerance, latency budget, failure semantics, ordering requirement, consumer count) and a stopping condition. This is the chapter's missing centre.
2. **Add the named patterns:** Enterprise Integration Patterns by reference plus the six or seven that matter most; saga and compensation; circuit breaker, bulkhead, retry with backoff; at-most-once, at-least-once, exactly-once as a vocabulary.
3. **Add** REST versus gRPC versus GraphQL as a modelled decision; webhooks versus polling; API gateway and backend-for-frontend; consumer-driven contract testing; schema compatibility rules.
4. **Keep the error and retry view, the accepted-versus-completed distinction and the interface catalogue.** These are the chapter's reason to exist.
5. Delete the duplicated table header `View | Main question | Best audience | Best time to use | Common mistake` shared with Chapters 16 and 17 (Rule 8).
6. Delete the FIG-18-01 production note: *"specified and registered, but source and SVG export are deferred until the author approves the diagram specification, as required by the repository diagram workflow."* Then produce the figure.
7. The eight exercise questions map to eight table rows. Rule 5.
8. Rule 12: first-person passage. Hook: a retry storm.

## Definition of done

- [ ] A rule for choosing the integration style, with named inputs and a stopping condition.
- [ ] Named integration patterns present.
- [ ] Delivery semantics vocabulary present.
- [ ] FIG-18-01 exists.
- [ ] Error and retry view intact.

## Do not

- Do not re-teach notation. Part II owns it.
- Do not add a cheat-sheet table that duplicates a Part II chapter's cheat sheet (Rule 8).
