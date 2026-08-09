---
task_id: "CH-06-bpmn"
file: "manuscript/part-02-modelling-languages/06-bpmn.md"
part: "II"
phase: 2
current_words: 4148
target_words: 6800
grade: "D+"
passes: "Pass A, Pass B, Pass C, Rule 3"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-06-bpmn: BPMN

**File:** `manuscript/part-02-modelling-languages/06-bpmn.md`
**Now:** 4148 words, grade D+. **Target:** 6800 words.
**Run:** Pass A, Pass B, Pass C, Rule 3
**Part's exclusive job:** Teach the notation. Symbols, glyphs, arrowheads, markers, and how to draw one from a blank page.

## Verdict from the review

**The most serious pedagogical failure in Part II.** The chapter teaches roughly twenty BPMN constructs and illustrates about eight.

Verified against all three `.bpmn` sources: **no parallel gateway, no inclusive gateway, no boundary event of any kind, no subprocess, no data object, no text annotation, no escalation, and all nineteen tasks are untyped** `<bpmn:task>` elements. A section is written about subprocesses and no subprocess is ever drawn. A section is written about data objects and annotations, with a specific worked recommendation, and no annotation appears in any figure.

The chapter breaks its own rule. Line 117 instructs: "If the reader needs to know that a customer support agent does the work, show a user or manual task... If the reader needs to know that a system calls a screening service, show a service task." FIG-06-02 has a Customer Service lane, a Compliance lane and a screening call, and every task in it is untyped.

Substantive errors:

## What to fix

1. **Line 107 is wrong.** "An intermediate message catch event is a waiting point... It is different from a task because no work is being performed while the process waits." BPMN has a **Receive Task**, which is precisely a task that waits for a message. Receive Task and Send Task are never mentioned in the chapter. Add them and give the reader a rule for choosing between a receive task and a message catch event, which is one of the commonest real BPMN questions.
2. **Line 194 conflates interrupting and non-interrupting boundary events.** In BPMN 2.0 the boundary is solid (interrupting) or dashed (non-interrupting) and the difference is the whole point. The escalation pattern recommended at line 190 usually *requires* a non-interrupting boundary event. Fix and illustrate.
3. **Catch versus throw is never distinguished.** The marker is unfilled for catch, filled for throw. The word 'catch' is used at line 107 and never defined against 'throw'.
4. **The implicit split trap is missing.** Two outgoing sequence flows from a task is a parallel split in BPMN 2.0, not a choice. This is the single most common beginner error and it is not in the mistakes list.
5. **No line-weight rule.** Start event thin circle, intermediate double circle, end thick circle. This is how you read a BPMN diagram at a glance.
6. **No gateway markers.** Line 127 says gateways are diamonds and stops. No X, +, O, pentagon or asterisk.
7. **No flow conventions.** The chapter devotes a whole section to sequence versus message flow and never says how to tell them apart visually (solid line with solid arrowhead versus dashed line with unfilled circle at source and open arrowhead at target).
8. **No task-type markers.** Line 115 lists five task types and gives none of the five glyphs.
9. **Notation plate FIG-06-00** must carry: the event matrix (start / intermediate / end x catch / throw x message, timer, error, signal, escalation, compensation, conditional, terminate) as a grid; gateway markers; task type markers; flow line styles; interrupting versus non-interrupting boundaries. This is the highest-value single figure in the book.
10. **Rebuild the three `.bpmn` sources** so every construct the chapter teaches appears in at least one figure. Type all nineteen tasks. Add a subprocess, a data object, a text annotation, a boundary timer and a boundary error.
11. **Add a before/after correction.** Chapter 3 does this for a payment diagram (FIG-03-02 flawed, FIG-03-03 reviewed). Reuse the technique for the notation that most needs it.
12. **Add the missing content:** token semantics (the mental model that makes gateways make sense); call activity; event subprocess; transaction subprocess; loop and multi-instance markers; the rule that a message flow may not connect two nodes inside the same pool; terminate end event; BPMN conformance classes (descriptive, analytic, executable); a one-line row each for choreography and conversation diagrams, which the scope statement at line 54 promises and never delivers.
13. **Delete line 82 entirely.** "This repository stores `.bpmn` files as the editable source for Chapter 6 figures..." The reader does not have this repository.
14. Six ordinal mistakes at 246 to 257; ten `answers:` openers. Apply Rule 7.
15. The six-row tooling table with a near-identical Caution column will date badly and displaces notation content. Cut to three rows or move to Chapter 61.
16. Rule 12: first-person passage. Hook: a process model that was drawn as a flowchart and what broke.

## Definition of done

- [ ] FIG-06-00 event/gateway/task/flow matrix exists.
- [ ] Every construct taught in prose appears in at least one figure. Verify with `grep` against the `.bpmn` sources for `parallelGateway`, `inclusiveGateway`, `boundaryEvent`, `subProcess`, `dataObject`, `textAnnotation`.
- [ ] All tasks in all figures are typed.
- [ ] Receive Task, throw events, interrupting versus non-interrupting, and the implicit split are all taught.
- [ ] One before/after correction figure pair.
- [ ] Zero repository talk.

## Do not

- Do not teach BPMN execution semantics beyond token flow. That is out of scope and the chapter is right to exclude it.
- Do not expand the tooling table.
