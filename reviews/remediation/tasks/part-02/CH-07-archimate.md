---
task_id: "CH-07-archimate"
file: "manuscript/part-02-modelling-languages/07-archimate.md"
part: "II"
phase: 2
current_words: 5542
target_words: 6500
grade: "D"
passes: "REWRITE against C260, Pass A, Pass B, Pass C, Rule 3"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-07-archimate: ArchiMate

**File:** `manuscript/part-02-modelling-languages/07-archimate.md`
**Now:** 5542 words, grade D. **Target:** 6500 words.
**Run:** REWRITE against C260, Pass A, Pass B, Pass C, Rule 3
**Part's exclusive job:** Teach the notation. Symbols, glyphs, arrowheads, markers, and how to draw one from a blank page.

## Priority: urgent, and for a commercial reason

**There is currently no book teaching ArchiMate 4.** The Open Group published it in April 2026. Wierda's *Mastering ArchiMate*, the standard reference, is still at Edition 3.2.

Rewritten properly against C260, this chapter becomes among the first published teaching material on ArchiMate 4. That is a marketing asset, a review hook, and a reason for an enterprise-architecture audience to buy the whole book. **The window closes the moment Wierda ships Edition 4.** Treat this as urgent rather than as a defect in the queue. See `reviews/POSITIONING-RESEARCH-2026-08-09.md` section 3.1.

One complication to handle with candour rather than a hedge: Archi 5.9 implements 3.2, so the reader cannot yet practise what this chapter teaches. Say so plainly, once, in the body, and tell them what to do in the meantime. That candour is itself a differentiator against reading the specification.

## Verdict from the review

**This chapter needs rewriting against the specification, not editing.** It correctly identified that ArchiMate 4 is current and then applied ArchiMate 4's *terminology* to ArchiMate 3.2's *structure*. The result actively misleads.

**The domain set is wrong.** ArchiMate 4's seven peer domains are Common, Business, **Digital**, Physical, Strategy, Motivation, Implementation and Migration. The chapter's sections are Strategy, Business, **Application**, **Technology**, Physical, Motivation, Migration. That is the 3.x layer list with "layer" replaced by "domain". Application and Technology are not domains in ArchiMate 4; they were merged into the Digital domain. The chapter contains zero occurrences of "Digital", "Common domain", "specialisation", "multiplicity".

**The behaviour-element consolidation gets eleven words.** Line 206: "In ArchiMate 4, behaviour concepts are streamlined across domains." What actually happened is that Business / Application / Technology Service collapsed into one generic Service, and the same for Process, Function, Event and Collaboration. Sixteen behaviour elements became four. This is the biggest change in the release.

**Consequently the chapter invents a notation.** "Service in the Application domain" appears three times, including in this sentence: "ArchiMate is stronger when the view must connect strategy, Services in the Business domain, Services in the Application domain, Services in the Technology domain, motivation and migration." That is unreadable, unsearchable against every other ArchiMate resource in the world, and it exists only because the author did not know that ArchiMate 4 handles this with **specialisation**. The chapter lists ten of the eleven relationship types and omits exactly the one that would have solved its own problem.

**The figures contain no ArchiMate notation.** Every element in FIG-07-02 is `rectangle "Customer Onboarding\nProcess\n<<Process>>\nBusiness domain"` and every relationship is a plain arrow with the relationship name as a text label. No element glyphs. No filled diamond for composition, no hollow diamond for aggregation, no line-with-ball for assignment, no dashed-with-hollow-triangle for realisation, no open arrowhead for serving. The reader outcome promises "Read basic ArchiMate 4 notation" and after six figures the reader has seen none.

## What to fix

1. **Rewrite the domain structure against C260.** Seven domains, correctly named, with the Digital domain replacing Application and Technology and the Common domain introduced.
2. **Teach specialisation properly.** It is the headline design principle of the release and the mechanism that replaces the old layered element set. Then delete every instance of 'Service in the Application domain' and use `<<Application>> Service`.
3. **Teach the behaviour-element consolidation** as its own section, with a before/after showing the 3.2 element set mapped onto the 4.0 set.
4. **Fix the Role treatment.** Line 185 presents Role as a business-only concept, which is 3.2 semantics. In ArchiMate 4 any active structure element, including an Application Component or a Device, can be assigned to a Role. This was done specifically to model human plus automated performers of one process.
5. **Complete the removed-element list.** Line 376 names Gap and Constraint. Also removed in 4.0: Contract, Representation, and all three Interaction elements.
6. **Add derivation rules.** The chapter tells the reader a derived relationship exists, calls it a 'shortcut', and never states the rule: a chain of structural relationships may be replaced by the weakest relationship in the chain. Without it the reader cannot tell a legitimate derived relationship from an invented one, which is the commonest ArchiMate review problem.
7. **Add relationship multiplicity** and the relationship validity matrix, with a worked example of how to use it.
8. **Fix the viewpoint section.** It defines a viewpoint as "a reusable way to select content for a concern" and then gives six rows, four of which are not ArchiMate viewpoints. The spec's actual mechanism is concerns, purpose (designing / deciding / informing), abstraction level and scope, plus a catalogue of example viewpoints. Teach that.
9. **Fix the probable modelling error in FIG-07-02.** The source contains `bs_open_profile -up-> cap_onboarding : serving`, a Business Service *serving* a Capability. Capabilities are realised by core elements. Check against the 4.0 validity matrix and correct.
10. **Notation plate FIG-07-00:** element glyphs by domain, with the active-structure / behaviour / passive-structure column split (which is what makes the language learnable), plus all eleven relationship arrowheads.
11. **Redraw all figures with real notation.** If PlantUML cannot render ArchiMate acceptably, produce them in Archi or draw.io. This is not optional; it is the chapter's stated reader outcome.
12. **Handle the tool-version problem honestly.** Line 89 says Archi 5.9 supports 3.2, not 4. So the reader is taught a version they cannot practise. Say so plainly in the body, once, and tell the reader what to do about it. Chapters 22, 57, 58, 59, 60 and 63 also cite ArchiMate 4 as normative without this caveat; log that in `CROSS-FILE-QUEUE.md`.
13. Cut the two tooling tables (thirteen vendor rows, all with generic Caution text) to one four-row table. This is the longest tooling passage in Part II and the chapter with the least notation content.
14. Six ordinal mistakes at 366 to 376. One use of 'you' in 5,542 words.
15. Rule 12: first-person passage. The chapter already has the best sentence in it, line 304: "Boxes without clear relationships are inventory, not architecture." Build outward from that.

## Definition of done

- [ ] Seven correctly named ArchiMate 4 domains.
- [ ] Specialisation, multiplicity, derivation rules and the validity matrix are all taught.
- [ ] Zero instances of 'Service in the Application domain'.
- [ ] FIG-07-00 glyph and arrowhead plate exists; all figures use real notation.
- [ ] The removed-element list is complete.
- [ ] The Archi version caveat appears once in the body and is queued for Chapters 22, 57 to 60 and 63.

## Do not

- Do not reproduce specification diagrams.
- Do not soften the tool-version problem into a hedge. State it once and move on.
