---
task_id: "CH-64-modelling-ai-augmented-systems"
file: "manuscript/part-06-practical-reference/64-modelling-ai-augmented-systems.md"
part: "VI (new chapter)"
phase: 2
current_words: 0
target_words: 5000
grade: "new"
passes: "write new, Pass C"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-64-modelling-ai-augmented-systems: Modelling AI-Augmented Systems and Governing AI-Drafted Models

**File:** `manuscript/part-06-practical-reference/64-modelling-ai-augmented-systems.md`
**Now:** 0 words, grade new. **Target:** 5000 words.
**Run:** write new, Pass C
**Part's exclusive job:** New teaching, placed after Chapter 63 as the book's forward-looking close. The rest of Part VI is reference form; this chapter is the exception.

## Verdict from the review

**This chapter does not exist and it is the highest-value single addition available to the book.** See `reviews/POSITIONING-RESEARCH-2026-08-09.md` section 4.

It is 2026. Frontier models read a repository, infer the current architecture, draft ADRs and generate C4 and Mermaid diagrams in minutes. Practitioners describe architectural drift under AI-assisted development as the live problem: throughput rises 20 to 30% while documented patterns and review guardrails fall behind. A modelling handbook published now that ignores this is dated on arrival.

Two developments make this a chapter rather than a paragraph.

**RAD-AI** (arXiv 2603.28735) proposes the first backward-compatible extension of arc42 (eight new sections) and C4 (three new diagram types) for documenting AI-augmented systems, with an EU AI Act compliance mapping. It frames itself explicitly as **new stakeholder concerns and viewpoints within ISO 42010**: probabilistic behaviour, drift governance, regulatory traceability. It names five ways AI-augmented systems defeat current documentation, beginning with non-deterministic behaviour, for which no notation exists to express confidence intervals or degradation profiles.

**AGENTS.md** is emerging as a rival to the ADR as the durable artefact that AI coding agents actually read.

Both land on ground this book already occupies: ISO 42010 viewpoints (Ch 2), C4 (Ch 5), ADRs (Ch 26), repository practice (Ch 63).

**And there is an angle available to no other author.** This book was produced with AI assistance under a source register, a diagram register, a decision log and a controlled identifier scheme. The repository contains an `AGENTS.md`. The book is written in the exact idiom the 2026 conversation is about. Treated openly this is not an embarrassment to be disclosed in the preface. It is a case study only this author can write.

## What to fix

1. **Section 1: modelling systems that contain AI.** Why a probabilistic component defeats the existing notations. What a C4 container holding a model must declare: model identity and version, training-data provenance, confidence and degradation profile, fallback behaviour, the human-in-the-loop point, and the boundary at which a probabilistic output becomes a committed decision. Work it on `HB-APP-043`, Horizon Bank's card fraud engine, which is already latency-bound and already makes decisions.
2. **Section 2: the missing notation.** Follow RAD-AI's framing and treat these as new viewpoints under ISO 42010 rather than a new language, which keeps it consistent with Chapter 2. Cover the three extended C4 diagram types and the arc42 section extensions. Say plainly what is not yet standardised.
3. **Section 3: governing models that an AI drafted.** The part nobody else can write. How do you review a diagram you did not draw? What evidence must a generated artefact carry to be trusted: source commit, prompt or instruction file, model and version, what a human verified, what nobody checked. Connect to Chapter 63's identifier and provenance rules and Chapter 62's severity model.
4. **Section 4: architectural drift under AI-assisted development.** Connect to the decay metric being added to Chapter 63. Explain why generated documentation drifts faster than hand-written documentation, not slower.
5. **Section 5: AGENTS.md versus the ADR.** What each is for, why agents read one and not the other, whether a team needs both. Reproduce a real example of each.
6. **Section 6: the book's own production, as a worked case.** Show the actual apparatus: `SOURCE_REGISTER.md`, `DIAGRAM_REGISTER.md`, `DECISIONS.md`, `AGENTS.md`, the controlled identifier scheme, the validators under `scripts/`. Say what worked, what failed, and what a reviewer should distrust. **Be specific about the failures.** The editorial review found fourteen chapters asserting 'No diagram source is created in this pass' while embedding rendered figures, and a deferral discipline that hardened into a substitute for content. Those are exactly the failure modes an AI-assisted production process produces. Naming them is worth more to the reader than any success story.
7. **Add the regulatory dimension** at the level an architect needs: EU AI Act traceability obligations, AIBOM as an extension of SBOM, and what each demands of the model.
8. **Rule 12 applies with full force.** This chapter cannot be written in the institutional voice. It is about the author's own practice.
9. Place it after Chapter 63, as the final chapter. It is the natural answer to 'why buy this rather than read the specifications'.

## Definition of done

- [ ] Model-bearing components have a stated declaration set, worked on a real Horizon Bank application.
- [ ] The ISO 42010 framing connects explicitly back to Chapter 2.
- [ ] A review procedure for AI-drafted artefacts exists, connected to Chapters 62 and 63.
- [ ] AGENTS.md and ADR are both reproduced and compared.
- [ ] The book's own production is treated as a case, **including its documented failures**.
- [ ] EU AI Act traceability and AIBOM are covered at architect level.
- [ ] First person throughout.
- [ ] 4,500 to 5,500 words.

## Do not

- Do not write this as a defence of AI-assisted authorship. Write it as architecture teaching that happens to have a self-referential case.
- Do not claim standardisation that does not exist. RAD-AI is a proposal, not a standard, and must be labelled as such.
- Do not omit the failures. They are the most credible content available to this chapter.
