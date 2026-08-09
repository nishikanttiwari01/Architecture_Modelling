---
task_id: "CH-05-c4-model"
file: "manuscript/part-02-modelling-languages/05-c4-model.md"
part: "II"
phase: 2
current_words: 4130
target_words: 6500
grade: "C+"
passes: "Pass A, Pass B, Pass C, Rule 3, Rule 4"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-05-c4-model: The C4 Model

**File:** `manuscript/part-02-modelling-languages/05-c4-model.md`
**Now:** 4130 words, grade C+. **Target:** 6500 words.
**Run:** Pass A, Pass B, Pass C, Rule 3, Rule 4
**Part's exclusive job:** Teach the notation. Symbols, glyphs, arrowheads, markers, and how to draw one from a blank page.

## Verdict from the review

**Highest-priority chapter in Part II.** C4 is in the subtitle, is the notation most readers will actually adopt, and gets 4,130 words against 8,126 for infrastructure. Simon Brown's own *The C4 Model* was published by O'Reilly in July 2026, so this chapter is now measured directly against its source.

The central failure: **the chapter never shows what goes inside a C4 box.** Brown's convention (name, type in square brackets, optional technology, short description) is the entire practical craft of C4. The chapter's own figure source proves the author knows it:

```
Container(api, "API Application", "Application service", "Handles orders, payments, returns and fulfilment integration.")
```

The reader sees it rendered in FIG-05-03 and is never told it is a convention, never told the four slots, never told to imitate it.

Also absent: **"every diagram must have a key"**, Brown's most-repeated instruction. The nine-item review checklist does not include it.

Two of the three cited sources are decorative: `[STRUCTURIZR-C4]` and `[C4-PLANTUML-2.9.0]` appear in Source requirements and References and Structurizr is never mentioned in the body.

## What to fix

1. **Notation plate FIG-05-00:** C4 element anatomy with the four slots labelled, plus a worked key/legend, plus relationship label convention (verb phrase, present tense, from the source's perspective, with protocol at process boundaries).
2. **Add the missing conventions as a named section:** element naming and description; the mandatory key; relationship naming; what 'system of interest' means, by name.
3. **State C4's most important meta-property, which the chapter never lands:** C4 defines abstractions, not a notation. You may render it in boxes and lines, UML, or anything else, provided you supply a key. This single fact resolves the whole 'C4 versus UML' section the chapter spends 15 lines on.
4. **Correct the overstatement at line 84.** "These components are not separately deployable services in the C4 sense" invites the reader to think C4 forbids the implementation. Brown's position is that the *container* is the deployable unit; C4 does not forbid anything. Rewrite.
5. **Add Structurizr and the DSL**, since both are cited. Include one worked diagrams-as-code example, given that the whole book is built on that approach.
6. **Add the material a reader needs and cannot get here:** C4 and microservices; what to do when a system has 40 containers; how C4 handles shared and off-the-shelf systems; C4 model *maintenance*, which is the hardest real problem.
7. **Apply Rule 4.** Figures currently run 01, 02, 03, **06**, 04, 05, 07, 08. FIG-05-06 appears at line 126 while FIG-05-04 does not appear until line 148. Renumber.
8. Seven identical `X answers: **question**` section openers. Reduce to two.
9. Delete the dead abstraction at line 65 ("The model is useful when the view matches the conversation") and the strawman at line 217 ("do not choose UML because it looks more formal").
10. Add the mandatory-key item to the review checklist.
11. Rule 12: first-person passage. Hook: an argument about whether something was a container.

## Definition of done

- [ ] FIG-05-00 anatomy plate exists.
- [ ] Element naming convention, key rule and relationship naming are taught explicitly.
- [ ] Structurizr appears in the body, or the citation is removed.
- [ ] Figures are contiguous and ascending.
- [ ] Chapter is at least 6,000 words.
- [ ] Review checklist includes the key/legend item.

## Do not

- Do not pad. Every added word must be a convention or a worked build.
- Do not reproduce Brown's own diagrams.
