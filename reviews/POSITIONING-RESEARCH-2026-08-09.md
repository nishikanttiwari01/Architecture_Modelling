---
title: "Outside-in positioning research"
date: 2026-08-09
purpose: "Test whether the remediation plan produces the best book on the subject, or only a defect-free one."
status: "Decision required from the author"
---

# Outside-in positioning research

## Why this document exists

The editorial review and the 80-file remediation plan share a weakness: they are a closed loop. The review was derived from the manuscript, and the plan was derived from the review. Nothing in either asked what the *best* book on this subject would contain that this one never considered.

This document closes that gap. It changes three things in the plan and raises one decision that only the author can make.

## Summary of what changed

| Finding | Effect on the plan |
|---|---|
| **Two time-limited market windows exist and the plan ignores both** | Two chapters get promoted from "fix" to "lead" |
| **The AI question is absent from the book, the review and the plan** | One new chapter, one new task file |
| **The BIAN Practitioner certification launched mid-2026 with a published syllabus** | `CH-49` gets an exact, checkable vocabulary target |
| **The book's real differentiator is not the one it is selling** | Positioning decision required |
| **217,500 words is still the wrong length for the stated audience** | Decision required |

---

## 1. The competitive set is three niches, not one

The book is currently positioned against "software architecture books". That is the wrong frame. The market has three distinct shelves and this manuscript straddles all three, which is why it is 700 pages and why no reader can be told confidently to buy it.

| Shelf | Who owns it | Status |
|---|---|---|
| **Architectural thinking** | *Head First Software Architecture* (beginner), Richards and Ford *Fundamentals* (mid), Bass, Clements and Kazman (academic) | Crowded and well served |
| **Diagramming and communication** | Brown, *The C4 Model* (O'Reilly, July 2026); Read, *Communication Patterns* (O'Reilly, 2023) | Recently reinforced |
| **Per-notation reference** | Wierda, *Mastering ArchiMate*; Silver, *DMN Method and Style*; Freund and Rücker, *Real-Life BPMN* | Deep, single-notation, stable |

Nothing sits across all three. That absence is what the book is betting on. The bet is defensible, but "covers six notations" is a commodity claim: it produces length, not preference. A reader who wants C4 buys Brown. The cross-notation book only wins if it offers something none of the three shelves does.

**It does. It just is not selling it.** See section 5.

## 2. What readers actually complain about

Recurring criticisms of the incumbents, from published reviews:

**Of Richards and Ford, *Fundamentals*:** the first half is praised, then "the book forgets all of its wonderful early advice and instead slips into sweeping generalizations and overly prescriptive claims" that "become so disconnected that they're tough to even gauge as meaningful engineering statements". Also criticised for the space given to the status of the architect role rather than the work.

**Of long architecture books generally:** "dense and heavy to read"; "boring and overly long"; "lack of clarity, lack of specifics, and not enough hands-on practice"; "no real software examples that would help readers apply theory in real life". And, most usefully:

> Some expected running case studies across chapters that would tie concepts together and show how they work in practice.

**Of *Head First Software Architecture*:** "a little too simplistic if you know some of the material already"; some found the repetition of topics boring.

**The read across.** The single most common complaint about the category is the absence of a running, connected case study with real worked application. This manuscript **has** one: Horizon Bank, with 90 applications, 106 interfaces, controlled identifiers, a decision log, a coverage matrix and traceability from need to verification. No competing title has anything comparable.

That asset is currently unusable because the case study has no friction, no numbers and no failures. The review already says this. What the review did not say is that **this is the book's competitive position, not a defect to tidy up.** Fixing Horizon Bank is not clean-up. It is the product.

Note also the mirror image: Richards and Ford are criticised for over-claiming. This book fails in the opposite direction, hedging every claim into meaninglessness. Both are failures of judgement, and readers punish both.

## 3. Two time-limited windows the plan ignores

### 3.1 ArchiMate 4

The Open Group published ArchiMate 4 in April 2026. **Wierda's *Mastering ArchiMate* is still at Edition 3.2.** There is currently no book teaching ArchiMate 4.

Chapter 7 is presently graded D because it applies ArchiMate 4's vocabulary to ArchiMate 3.2's structure. The task file treats this as an error to correct. It is more than that: **rewritten properly against C260, Chapter 7 becomes among the first published teaching material on ArchiMate 4.** That is a marketing asset, a review hook and a reason for an enterprise-architecture audience to buy the whole book.

The window closes the moment Wierda ships Edition 4. Treat Chapter 7 as urgent, not as a defect in the queue.

One complication the book must handle honestly rather than hedge: tool support lags. Archi 5.9 implements 3.2. A chapter that teaches a specification the reader cannot yet open must say so plainly and tell them what to do in the meantime. That candour is itself a differentiator against a specification document.

### 3.2 The BIAN Practitioner certification

This is the larger finding.

BIAN launched a certification roadmap in 2026: a Foundation level feeding four Practitioner paths (Enterprise Architect, Solution Architect and Developer, Data Architect, Business Professional). The Banking Architecture Practitioner exam is 60 questions in 60 minutes, 70% to pass, and launched mid-2026.

Three facts matter:

1. **The official text is Van Haren's *BIAN 2nd Edition: a framework for the financial services industry*.** That is the incumbent, and it is a framework summary.
2. **The syllabus is tested at Bloom Levels 1 and 2 only: Remembering and Understanding.** There is no Applying, Analysing or Evaluating level anywhere in the exam.
3. **Self-study is not permitted for the Practitioner course.** Candidates must take accredited training, which costs money and time.

So the market contains a growing, certified, motivated audience; an official text that teaches the framework conceptually; and **no published book that shows BIAN applied end to end to a real bank with worked Service Domain mappings.** Bloom Level 3 and above is unoccupied.

That is precisely what Part V claims to be and currently is not.

**This changes the value of `CH-49` from "fix a weak chapter" to "occupy an empty category."** It also resolves the question of whether BIAN belongs in the book: not only does it belong, it may be the strongest commercial asset in the manuscript, provided the mappings are actually done.

### 3.3 The syllabus gives `CH-49` an exact target

The Practitioner syllabus publishes its key terms. This is now the checklist for Part V, and the manuscript currently contains almost none of it:

| Syllabus term | Occurrences in the manuscript |
|---|---|
| Service Domain | 88 (generic use, no named domains) |
| Control Record | 4, definitional only |
| Behaviour Qualifier | 1, undefined |
| Functional Pattern | **0** |
| Information Profile | **0** |
| Action Term | **0** |
| Generic Artifact | **0** |
| Business Object Model / BIAN BOM | **0** |
| Service Operation | **0** |
| Semantic API Endpoint | **0** |
| Service Connection | **0** |
| First Order Connection | **0** |
| Wireframe | 1, undefined, in a bullet |
| Frame of Reference | **0** |
| Tailoring / Customising the BIAN Architecture | **0** |
| Business Area | 2, in a glossary list |
| Business Capability | present |
| BIAN Metamodel | **0** |
| BIAN and TOGAF | absent from Part V |

The syllabus also weights its topics: the architecture itself is 36% of the exam, applying the standard across layers and transversal views is 27%, general application ability is 12%, framework introduction 12%, principles 10%, BIAN and TOGAF 3%. Part V's current shape does not match that distribution: it is heavy on domain narrative and empty on metamodel and application.

**Recommendation: align Part V's coverage to the published syllabus, then exceed it by taking the reader to Bloom Level 3.** That gives the section a defined scope, a defined audience, and a claim no competitor can make.

## 4. The AI gap is real, and there is a foundation to build on

It is 2026. Frontier models read a repository, infer the architecture, draft ADRs, and generate C4 and Mermaid diagrams in minutes. Practitioners describe architectural drift under AI-assisted development as the live problem: throughput rises 20 to 30% while documented patterns and review guardrails fall behind.

Two specific developments make this a chapter rather than a paragraph:

**RAD-AI** (arXiv 2603.28735) proposes the first backward-compatible extension of arc42 (eight new sections) and C4 (three new diagram types) for documenting AI-augmented systems, with an EU AI Act compliance mapping. It explicitly frames itself as **new stakeholder concerns and viewpoints within ISO 42010**: probabilistic behaviour, drift governance, regulatory traceability. It identifies five ways AI-augmented systems defeat current documentation, starting with non-deterministic behaviour for which no notation exists to express confidence intervals or degradation profiles.

**AGENTS.md is emerging as a rival to the ADR** as the durable artefact AI coding agents actually read.

Both land directly on ground this book already occupies. It teaches ISO 42010 viewpoints in Chapter 2, C4 in Chapter 5, ADRs in Chapter 26 and repository practice in Chapter 63. Extending those to AI-augmented systems is a natural next chapter, not a bolt-on.

And there is an angle available to this author that is available to nobody else. **This book was produced with AI assistance, under a source register, a diagram register, a decision log and a controlled identifier scheme.** The repository contains an `AGENTS.md`. The book is written in the exact idiom the 2026 conversation is about. Treated openly, that is not an embarrassment to be disclosed in the preface; it is a case study only this author can write.

**Recommendation: add one chapter, "Modelling AI-augmented systems and governing AI-drafted models."** It is the single highest-value addition available, it is defensible, and it dates the competition rather than the book.

## 5. The differentiator the book is not selling

Stated on the cover: breadth of notation coverage. That is a commodity claim that produces a 700-page book.

Actually unique to this manuscript, and absent from every competitor:

1. **A governed, connected case study** running across every part, with controlled identifiers, a decision register and a coverage matrix. This is the thing reviewers say the whole category lacks.
2. **Cross-artefact traceability**, demonstrated in Chapter 12 (T12-01 to T12-08 carried across DFD, attack tree and control map) and in Part IV (`NEED` to `FR` to `QA` to `CON` to `ADR` to `VT`). Nobody else shows this working.
3. **A method for deciding what not to draw**, in Chapter 58's explicit exclusions with reasons.
4. **Banking depth** that a general architecture book cannot carry and a BIAN framework text does not attempt.

Those four, combined, are a real book. Notation coverage is the delivery mechanism, not the product.

**The subtitle should sell the case study and the selection method, not the notation list.**

## 6. Length remains a problem

The remediation plan targets 217,500 words, roughly 700 pages.

Reference points: technical and academic nonfiction typically runs 60,000 to 120,000 words, about 200 to 400 pages. General nonfiction optimum is cited at 100 to 250 pages. *Head First Software Architecture* owns the beginner slot precisely by being light, and is still criticised for repetition. Readers of 500-page architecture books already complain they are "dense and heavy".

A 700-page volume titled *A Practical Beginner's Handbook* is a category error that chapter-level fixing cannot resolve. Cutting 35,000 words from 252,000 does not change the shelf it sits on.

This is the one finding that conflicts directly with the fix-in-place decision, and it is the author's call.

---

## Recommendation

### Adopt without further discussion

1. **Add the AI chapter.** New task file `CH-64-modelling-ai-augmented-systems`. Highest-value single addition, first-mover, and it retires the awkwardness about the book's own production by turning it into content.
2. **Promote Chapter 7 to urgent.** Rewrite against C260 now, while no ArchiMate 4 book exists. Amend `CH-07` accordingly.
3. **Retarget `CH-49` to the BIAN Practitioner syllabus.** Use the published key-terms list as the completion checklist and match the syllabus topic weighting. Amend `CH-49` accordingly.
4. **Reframe Horizon Bank's friction as the product, not as clean-up.** The numbers, deadlines, failures and constraints that Rule 6 demands are the book's competitive position. Raise their priority across Part V.
5. **Rewrite the subtitle** to sell the case study and the selection method rather than the notation list.

### Decide

6. **Length and format.** Three options, in descending order of commercial strength and ascending order of disruption to the current plan:

   **(a) Two books.** *Architecture Modelling: choosing and reading the right diagram* at roughly 130,000 words, and *BIAN in Practice: a worked bank architecture* at roughly 60,000, aimed squarely at the new Practitioner certification. Each is a normal-length book with a clear buyer. This is the strongest commercial answer and it reverses the earlier decision.

   **(b) One book, hard cut to 150,000.** Keep everything, cut Part III and Part VI far harder than the current plan, and move all reference material to appendices. About 480 pages. Defensible, still long.

   **(c) One book at 217,500 as planned.** Complete, authoritative, and hard to place on a shelf. Works better as a reference or a course text than as a handbook.

I recommend **(a)**, and I should have argued for it before building the plan rather than accepting the brief. The BIAN certification finding is what changed my view: there is now a defined, paying, growing audience for the banking half as a standalone title, and no incumbent above Bloom Level 2.

---

## Sources

- [The C4 Model: Visualizing Software Architecture, O'Reilly, July 2026](https://www.oreilly.com/library/view/the-c4-model/9798341660113/)
- [Communication Patterns, Jacqui Read, O'Reilly](https://jacquiread.com/books/communication-patterns/)
- [Head First Software Architecture, O'Reilly](https://www.oreilly.com/library/view/head-first-software/9781098134341/)
- [Fundamentals of Software Architecture, reader reviews](https://www.goodreads.com/book/show/44144493-fundamentals-of-software-architecture)
- [Book Review: Fundamentals of Software Architecture, Chris Kiehl](https://chriskiehl.com/article/review-of-fundamentals-of-architecture)
- [The Ultimate List of Best Software Architecture Books, workingsoftware.dev](https://www.workingsoftware.dev/the-ultimate-list-of-software-architecture-books/)
- [Mastering ArchiMate Edition 3.2, Gerben Wierda](https://www.amazon.com/Mastering-ArchiMate-3-2-introduction-architecture/dp/9083143430)
- [ArchiMate 4 Specification (C260), The Open Group](https://publications.opengroup.org/c260)
- [Syllabus: BIAN Banking Architecture Practitioner Certification v3.4, Van Haren](https://www.vanharen.net/wp-content/uploads/2026/02/syllabus-BIAN-Banking-Architecture-Practitioner-3.4.pdf)
- [BIAN Certification 2026 update and prices, Van Haren](https://www.vanharen.net/news/bian-certification-updaten-2026/)
- [BIAN Training and Certification](https://bian.org/training-and-certification/)
- [RAD-AI: Rethinking Architecture Documentation for AI-Augmented Ecosystems, arXiv 2603.28735](https://arxiv.org/html/2603.28735)
- [AGENTS.md vs Architecture Decision Records, AI Advances](https://ai.gopubby.com/agents-md-is-the-ew-architecture-decision-record-adr-3cfb6bdd6f2c)
- [Leveraging AI for System Design and Architecture Decisions, metacto](https://www.metacto.com/blogs/leveraging-ai-for-system-design-and-architecture-decisions)
- [How long should a book be, Josh Bernoff](https://bernoff.com/blog/how-long-should-your-book-be)
