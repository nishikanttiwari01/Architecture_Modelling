---
task_id: "GLOBAL-05-notation-plates"
file: "diagrams/**"
part: "Global"
phase: 2
current_words: 0
target_words: 0
grade: "blocking"
passes: "Rule 3, Rule 4"
claimed_by: ""
claimed_at: ""
status: "open"
---

# GLOBAL-05-notation-plates: Produce one notation plate per Part II chapter

**File:** `diagrams/**`
**Now:** 0 words, grade blocking. **Target:** 0 words.
**Run:** Rule 3, Rule 4
**Part's exclusive job:** Cross-cutting repository and manuscript integrity.

## Verdict from the review

This is the book's central teaching failure. Across Part II's 57,885 words the reader is never shown BPMN gateway markers, event line weights, catch versus throw fills, interrupting versus non-interrupting boundaries, ArchiMate element glyphs or relationship arrowheads, crow's-foot cardinality, DMN DRD shapes or decision-table layout, or UML relationship diamonds.

Every chapter has a "How to read X notation" table. Every one describes what elements *mean*, never what they *look like*. A reader finishing Part II can tell you a BPMN gateway is a diamond. They cannot draw an inclusive gateway.

The figures do not compensate. ArchiMate figures are plain PlantUML rectangles with text stereotypes and identical arrows. The EventStorming board uses none of EventStorming's colours. FIG-09-01 is a PlantUML image of a markdown table printed three lines above it.

## What to fix

1. For each Part II chapter, create `FIG-NN-00`, a **notation plate** whose only job is to display the symbol set. Caption it `Figure FIG-NN-00. <Notation> symbol reference.` It is a key, not an example.
2. Required plates: **Ch 4** UML relationship arrowheads and multiplicity; **Ch 5** C4 element anatomy (name / type / technology / description) plus the mandatory key; **Ch 6** BPMN event matrix (start/intermediate/end x catch/throw x message, timer, error, signal, escalation, compensation, conditional, terminate), gateway markers X + O pentagon asterisk, task type markers, sequence versus message flow line styles, interrupting versus non-interrupting boundary; **Ch 7** ArchiMate element glyphs by domain and the eleven relationship arrowheads; **Ch 8** crow's foot with optionality, plus IE and Barker variants; **Ch 9** DRD shapes and decision-table layout with hit policy in the top-left cell; **Ch 10** EventStorming sticky colours (orange domain event, blue command, lilac policy, large yellow aggregate, pink external system, small yellow actor, red hot spot, green read model); **Ch 11** UML deployment node, device, execution environment and artefact shapes; **Ch 12** DFD element shapes and trust-boundary convention; **Ch 13** as required by the techniques it covers.
3. Follow `WORKFLOW.md` section 4 in full, including the specification step. These are the highest-value figures in the book and must not be rushed.
4. Replace the ArchiMate figures (Ch 7) so they use real glyphs and arrowheads, not rectangles with text stereotypes. If PlantUML cannot render them acceptably, produce them in Archi or draw.io.
5. Replace FIG-10-03 so the EventStorming board uses the real colours.
6. Delete FIG-09-01 and replace it with the decision-table layout plate. The current figure duplicates a markdown table three lines above it.
7. Apply **Rule 4** and renumber Chapter 5 (currently 01, 02, 03, 06, 04, 05, 07, 08) and Chapter 12 (gap at 12-03) so figures appear in ascending order.
8. Every plate must pass `scripts/validate-diagrams.py`, `scripts/check-diagram-register.py`, and Chapter 59's own 12-point rubric including the 12-point minimum label size. The current atlas lands between 1.6 and 11.1 point, which is why Chapter 59's rubric fails against the book itself.

## Definition of done

- [ ] A `FIG-NN-00` notation plate exists, is registered, and is referenced in prose for each of Chapters 4 to 13.
- [ ] No Part II chapter teaches a symbol it does not show.
- [ ] Chapter 5 and Chapter 12 figure numbers are contiguous and ascending.
- [ ] Every figure in the book meets the 12-point label minimum from Chapter 59.

## Do not

- Do not reproduce diagrams from the OMG, Open Group or BIAN specifications. Draw originals.
- Do not use colour as the only carrier of meaning, including on the EventStorming plate. Add a text label to every sticky type.
