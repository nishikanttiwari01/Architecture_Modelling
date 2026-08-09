---
task_id: "CH-02-model-view-viewpoint"
file: "manuscript/part-01-fundamentals/02-model-view-viewpoint.md"
part: "I"
phase: 2
current_words: 3744
target_words: 3900
grade: "B-"
passes: "Pass A, Pass B, Pass C"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-02-model-view-viewpoint: Model, View and Viewpoint

**File:** `manuscript/part-01-fundamentals/02-model-view-viewpoint.md`
**Now:** 3744 words, grade B-. **Target:** 3900 words.
**Run:** Pass A, Pass B, Pass C
**Part's exclusive job:** Vocabulary, and how to read a diagram. No notation teaching, no quality rules, no mistake catalogues.

## Verdict from the review

The best chapter in Part I and genuinely well pitched. The four-row Term / Plain explanation / Practical test table is excellent, and this is the clearest teaching sentence in Part I:

> "Security" is a topic. "Where does customer data cross a trust boundary?" is a concern that can guide a model.

The insistence that "Those views can all describe the same store. They should not contain identical detail. If they did, at least two of them would be poorly designed" is exactly the right register.

Two accuracy problems, both about ISO/IEC/IEEE 42010:2022.

## What to fix

1. **Correspondence is narrowed.** The Expert-note table says "Correspondence between views: A recorded relationship that helps show how elements in different views agree or relate." 42010 defines correspondences between architecture description elements generally, not view-to-view only. Correct it. This is the chapter that claims precision.
2. **Undeclared additions to a standards template.** The 'Practical viewpoint specification template' adds `Consistency rules` and `Exclusions`, which are author fields, not 42010 fields, and never says so. Part IV chapters are scrupulous about this distinction. Add the same line here: mark author additions explicitly.
3. **Citation standard.** The reference is a bare 'ISO/IEC/IEEE 42010:2022, architecture-description vocabulary and concepts' with no access date, while Parts IV and VI use full dated citations. Standardise on the fuller form book-wide.
4. Run Pass A and Pass B.
5. **Rule 12:** add a first-person passage. Good hook: a viewpoint that was specified and then ignored, and what happened.

## Definition of done

- [ ] The correspondence definition matches 42010.
- [ ] Author additions to the viewpoint template are marked as such.
- [ ] Citation format matches Parts IV and VI.
- [ ] First-person passage or marker present.

## Do not

- Do not expand this chapter into diagram-quality territory. That is Chapter 59's job.
