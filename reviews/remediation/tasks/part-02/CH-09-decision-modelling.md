---
task_id: "CH-09-decision-modelling"
file: "manuscript/part-02-modelling-languages/09-decision-modelling.md"
part: "II"
phase: 2
current_words: 5634
target_words: 6200
grade: "C"
passes: "Pass A, Pass B, Pass C, Rule 3, Rule 10"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-09-decision-modelling: Decision Modelling and DMN

**File:** `manuscript/part-02-modelling-languages/09-decision-modelling.md`
**Now:** 5634 words, grade C. **Target:** 6200 words.
**Run:** Pass A, Pass B, Pass C, Rule 3, Rule 10
**Part's exclusive job:** Teach the notation. Symbols, glyphs, arrowheads, markers, and how to draw one from a blank page.

## Verdict from the review

Conceptually the best-structured chapter in Part II. The policy / rule / decision / logic / result / action vocabulary table is the clearest thing in the part and is not done this well elsewhere. The decision-table quality checks (completeness, gaps, overlaps, contradictions, unreachable rules, undefined inputs, missing inputs) are what an experienced reviewer actually does. The warning about duplicating rules in both a BPMN gateway and a DMN table is a real failure mode stated crisply.

Notationally, the same hole as everywhere else.

**The FEEL comparison example is wrong as a unary test.** Line 148 gives `= "Domestic"`. In a DMN decision table input entry you write `"Domestic"`. The unary test grammar takes an endpoint or a comparison operator from `<, <=, >, >=`; `=` is not part of simple positive unary test syntax. It is presented alongside `>= 50` and `< 50`, which *are* valid, so a beginner will conclude all three are the same kind of thing.

**FIG-09-01 is a PlantUML rendering of a markdown table printed three lines above it.** It is the most decorative figure in Part II.

## What to fix

1. **Fix the FEEL unary test error at line 148.** Then add a short section distinguishing unary test grammar from full FEEL expression grammar, because this is exactly where beginners go wrong.
2. **Notation plate FIG-09-00:** DRD element shapes (Decision as a rectangle, Input Data as a rectangle with rounded left and right ends, Business Knowledge Model as a rectangle with two clipped corners, Knowledge Source as a document shape with a wavy bottom edge), plus decision-table layout with the hit policy in the top-left cell, inputs left of the double line, outputs right, rule numbers down the side.
3. **Delete FIG-09-01** and replace it with the layout plate.
4. **Group the hit policies.** The eleven-row table is correct. Add the single-hit (U, A, P, F) versus multiple-hit (C, C+, C<, C>, C#, R, O) split, which is how the spec organises them and how a reader will remember them.
5. **Add DMN conformance levels CL1, CL2, CL3.** The chapter spends a section warning about tool conformance claims and tells the reader to 'record the DMN file version' without saying what levels exist.
6. **Add boxed expressions.** Line 90 says a decision 'may use a decision table, literal expression, boxed expression or other DMN expression' and explains none of them. Cover context, invocation, list, relation and function at least by shape and purpose.
7. **Add decision table orientation** (rules as rows, rules as columns, crosstab) and default output values.
8. **State what the FEEL coverage excludes.** The reader outcome promises 'beginner-level FEEL examples', which is defensible, but say so.
9. **Add a worked governed decision entry**, matching Chapter 10's `PaymentPosted` catalogue entry. The current governance section is thirteen bullet points of fields with no worked example.
10. **Add a deliberately broken decision table** for the reader to fix using the quality checks the chapter already provides. This is the best exercise available to this chapter and it is missing.
11. **Rule 10:** four `Accessibility text:` paragraphs appear as bare labelled paragraphs in the running prose. Chapters 4 to 8 do not have these; 9 to 13 do. Move to alt attributes and the diagram register.
12. Four identically shaped 'Read the figure...' paragraphs. Eleven `answers:` openers. Eight ordinal mistakes. One use of 'you'.
13. Delete the internal editorial note in Source requirements about OMG beta material, or make it a footnote.
14. Delete 'Governance should be proportionate' at line 380. Three words of content in an otherwise strong section.
15. Rule 12: first-person passage. Hook: rules that lived in two places and diverged.

## Definition of done

- [ ] The FEEL unary test error is corrected and the grammar distinction is taught.
- [ ] FIG-09-00 DRD shape and table layout plate exists; FIG-09-01 is gone.
- [ ] Hit policies are grouped single-hit versus multiple-hit; conformance levels present.
- [ ] Boxed expressions are covered.
- [ ] A broken-table exercise exists.
- [ ] Zero `Accessibility text:` paragraphs in the body.

## Do not

- Do not attempt full FEEL coverage. Scope it and say so.
- Do not lose the vocabulary table or the quality checks. They are the chapter's reason to exist.
