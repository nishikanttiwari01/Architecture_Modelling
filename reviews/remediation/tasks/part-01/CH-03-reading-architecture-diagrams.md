---
task_id: "CH-03-reading-architecture-diagrams"
file: "manuscript/part-01-fundamentals/03-reading-architecture-diagrams.md"
part: "I"
phase: 2
current_words: 3260
target_words: 3700
grade: "C"
passes: "rebuild, Pass A, Pass B, Pass C"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-03-reading-architecture-diagrams: How to Read Architecture Diagrams

**File:** `manuscript/part-01-fundamentals/03-reading-architecture-diagrams.md`
**Now:** 3260 words, grade C. **Target:** 3700 words.
**Run:** rebuild, Pass A, Pass B, Pass C
**Part's exclusive job:** Vocabulary, and how to read a diagram. No notation teaching, no quality rules, no mistake catalogues.

## Verdict from the review

The chapter promises "a repeatable method for interpreting architecture diagrams" and **no method is ever named or numbered.** What it actually contains: five questions about elements, five about arrows, five about boundaries, six about hidden assumptions, a ten-row review-questions table, eleven key takeaways and a thirteen-item checklist. Roughly 55 questions and 24 assertions, against one worked reading of about 20 lines whose six-bullet fault list restates the figure caption.

A reader finishes with a questionnaire, not a skill.

The duplication is real and unmanaged. This chapter's flawed-diagram fault list maps one-to-one onto Chapter 60's section headings. Its colour rule is a weaker draft of Chapter 59's three subsections on colour vision deficiency and WCAG contrast. Its 13-item checklist is a weaker draft of Chapter 62's general diagram review. **Chapter 3 is the pre-echo of three later chapters and loses to all three.**

## What to fix

1. **Name and number a method.** Three passes, each with a stopping condition. Suggested: *Pass 1 Orientation* (what kind of thing is this, who drew it, what is it claiming); *Pass 2 Structure* (boundaries, elements, relationships, direction); *Pass 3 Interrogation* (what is missing, what is assumed, what could this be hiding). Every question currently in the chapter gets assigned to exactly one pass and is deleted from wherever else it appears.
2. **Add two more worked readings at increasing difficulty**, and put at least one *before* the answer so the reader reads it cold and then compares. The current single reading is too easy and its answers are visible in the caption above it.
3. **Strip the quality and mistake material** and cross-reference forward: `See Chapter 59 for how to produce a diagram that survives this reading, and Chapter 60 for the defects it most often exposes.` Under the one-job-per-part contract this chapter owns *reading*, not *quality* and not *defects*.
4. The 13-item review checklist must become a reader self-test on a diagram they have been handed, not a producer's checklist.
5. Run Pass A and Pass B.
6. **Rule 12:** the chapter's own prerequisites line already contains the best sentence in Part I: 'bring a diagram you have been handed and never fully understood'. Build the first-person passage around exactly that experience.

## Definition of done

- [ ] A named, numbered, multi-pass method with stopping conditions.
- [ ] Three worked readings, at least one presented cold.
- [ ] Zero overlap with Chapter 59's colour and contrast material and Chapter 60's defect list, beyond cross-references.
- [ ] The checklist is a reader self-test.

## Do not

- Do not teach any notation here.
- Do not keep parallel question lists. Every question belongs to exactly one pass.
