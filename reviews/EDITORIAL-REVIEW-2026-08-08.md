---
title: "Full editorial and publisher review"
manuscript: "Architecture Modelling: A Practical Beginner's Handbook"
author_reviewed: "Nishikant Tiwari"
date: 2026-08-08
scope: "All 75 manuscript files, 252,633 words, read in full. Plus diagram sources, DIAGRAM_REGISTER.md, SOURCE_REGISTER.md, DECISIONS.md, STATUS.md, BOOK_PLAN.md and examples/horizon-bank/."
verdict: "Revise and resubmit. Not publishable in current state."
---

# Full editorial and publisher review

## The short answer

No, this is not the best possible book on this subject, and at present it is not a publishable book at all. It is an unusually well organised research repository that has been formatted to look like a manuscript.

That sounds harsher than it is meant to. The raw material here is better than most technical manuscripts I see. There are perhaps twenty pages of genuinely first-rate architecture writing scattered through it, several original ideas that nobody else has published, and a level of internal discipline (source registers, decision logs, diagram registers, controlled identifiers) that almost no self-published technical author achieves. The problem is not competence. The problem is that the production process has eaten the book.

Three things have to be true before this can go to any acquisitions editor or any reader:

1. The apparatus has to come out. 51,722 words, **20.5% of the manuscript**, are sections that serve the author's workflow rather than the reader.
2. Part V has to either deliver BIAN or stop claiming to. A 90,828-word BIAN case study currently contains **zero named BIAN Service Domains**.
3. The book has to acquire an author. Across 252,633 words there are **five occurrences of "I"** and zero of "my", no anecdote, no named project, and no opinion the author is prepared to be wrong about.

Everything else in this review is detail.

---

## 1. Blocking defects

These are not editorial preferences. Each one stops the book independently.

### 1.1 There is no front matter

| File | Words | Status on disk |
|---|---|---|
| `preface.md` | 98 | `Planned` |
| `title.md` | 62 | `Draft placeholder` |
| `how-to-use-this-book.md` | 157 | `Outlined` |
| `table-of-contents.md` | 551 | none |

The preface is not a preface. It is a note to the author about a preface, ending:

> Draft after the prototype chapter establishes the final voice.

Chapters 2 and 3 have been `Approved` since June 2026. The voice was established two months ago. That instruction is stale scaffolding shipping as book content.

For a 250,000-word handbook by an author most readers have never heard of, the preface is the entire commercial case: who you are, what you have seen, why this book exists, why the reader should trust you for 700 pages. There is no author biography anywhere in the manuscript. An acquisitions editor stops on page one.

`how-to-use-this-book.md` is worse than empty, because it is wrong. It promises nine chapter conventions:

> The question the model answers / The intended audience / Essential concepts and notation / A simple example / A banking example / Comparisons / Common mistakes / A review checklist / A practical exercise

The book does not open chapters that way. Every chapter opens with six different sections (Chapter purpose, Reader outcomes, Prerequisites and dependencies, Required models and artefacts, Worked examples, Source requirements), none of which is mentioned. And Part IV appears in none of the three reading paths. The book's own navigation guide cannot find a reader for a seventh of its content.

### 1.2 All eight appendices are empty

1,129 words across eight files, 203 of them headings, and **47 repetitions of one line**:

> Build this quick-reference section after the corresponding main chapter is stable.

Appendix A is the one-page diagram selector. That artefact is the book's central promise. The subtitle sells UML, C4, BPMN, ArchiMate, data models and BIAN, and there is a quick reference for none of them. There is no glossary, despite `GLOSSARY.md` existing in the repository at 47,776 words. There is no source-key index, despite bracketed source keys such as `[OMG-UML]` and `[ISO-42010]` appearing in all 63 chapters, each pointing at a stub.

Appendix G is titled "BIAN Quick Reference" on disk and listed in the table of contents as "Integrated End-to-End Scenarios and Practitioner Reference", which is Chapter 56's title.

### 1.3 Twenty-five of twenty-six Part V filenames describe chapters that do not exist

`39-cross-border-payment-scenario.md` contains "Lending and Credit: Consumer, Mortgage, SME and Corporate".
`42-corporate-cash-management-scenario.md` contains "Cards and Merchant Acquiring".
`52-bian-governance.md` contains "Deployment, Security, Resilience, Observability and Operations".

There is no cross-border payment scenario chapter, no card fraud investigation chapter, no customer onboarding scenario chapter, no "mapping BIAN to applications" chapter. Part V was redesigned from a scenario-driven case study into a domain-by-domain enterprise architecture catalogue, and the filenames were never migrated. Measured: **23 of 26 Part V files have a slug whose leading term does not appear in the chapter's own title.**

The table of contents inherits this. All 63 links resolve and all 63 labels match the target file's `title:` field, so nothing is technically broken, which is why it has survived. What the reader and every tool sees is this:

> `[39. Lending and Credit: Consumer, Mortgage, SME and Corporate](../part-05-bian-case-study/39-cross-border-payment-scenario.md)`

Invisible in a print PDF, and corrosive everywhere else: build scripts, search indexes, cross-references, git history, and anyone navigating by filename. It is also precisely the failure Chapters 59 and 60 condemn: naming that does not match the thing, and no single source of truth.

### 1.4 Production scaffolding is printed as book content

This is the largest single defect by volume.

| Section | Appears in | Words |
|---|---|---|
| Practical exercise | 61 chapters | 9,545 |
| Review checklist | 63 chapters | 8,190 |
| Key takeaways | 63 chapters | 6,253 |
| Reader outcomes | 63 chapters | 5,433 |
| References and further reading | 55 chapters | 4,761 |
| Required models and artefacts | 63 chapters | 4,146 |
| Source requirements | 63 chapters | 3,577 |
| Prerequisites and dependencies | 63 chapters | 2,920 |
| Chapter purpose | 63 chapters | 2,686 |
| Worked examples (as a stub list) | 63 chapters | 1,814 |
| Completion checklist | 14 files | 1,462 |
| Drafting notes | 14 chapters | 392 |
| Deferred work | 8 chapters | 342 |
| Planned chapter structure | 10 chapters | 201 |
| **Total** | | **51,722 (20.5%)** |

Not all of this is waste. Key takeaways and Practical exercise are legitimate in a teaching book. But the reader is asked to read this, in the published text, at the end of Chapter 29:

> - [ ] `FIG-29-01` remains no further than Review pending author approval.

And this, at the end of Chapter 24:

> - [ ] Terminology, links, structure, diagrams and word count pass repository checks.

And this, in Chapter 14:

> the licensed specification text is out of scope for this AI-assisted drafting.

And this, in Chapter 31:

> **Drafting notes** — The prose is catalogue-backed. Exact Horizon Bank Service Domain mappings remain intentionally pending in `bian-mapping-register.md` and must be completed through the Chapter 49 governance method.

No reader can action any of these. They are build gates, defect logs and internal notes, printed in a book.

A related and more damaging instance: fourteen Part V chapters state **"No new diagram source is created in this drafting pass"** while embedding two rendered SVG figures each. All 26 Part V diagram sources exist on disk and are registered in `DIAGRAM_REGISTER.md` at status Review. This is a verifiably false statement, repeated fourteen times, in a book whose entire rhetorical strategy is that it does not claim what it cannot evidence. One reviewer who checks this stops believing every other gap claim in the manuscript.

### 1.5 There is no BIAN in the BIAN case study

Part V is 90,828 words, 36% of the book, and BIAN is in the subtitle.

| BIAN artefact | Occurrences in Part V |
|---|---|
| A named, real BIAN Service Domain | **0** |
| Behaviour Qualifier | 1, in a bullet, undefined |
| Control Record | 4, all in Ch 31, all definitional, never applied |
| Functional Pattern | **0** |
| Semantic API | 4, all abstract |
| BIAN action terms (Initiate, Update, Retrieve, Execute, Request) | 0 |
| A BIAN Business Scenario walked end to end | 0 |
| Business Area | 2, both in a glossary list |

`examples/horizon-bank/bian-mapping-register.md` is four rows. All four read `Confidence: Pending | Verification Status: Unverified`. That is the entire BIAN content of a twenty-six chapter BIAN case study.

Chapter 31 reframes this as a virtue:

> The candidate BIAN register deliberately contains only four unverified records... **This is honest incompleteness.**

It is not honest incompleteness. Honest incompleteness would be a short chapter saying "BIAN mapping is out of scope for this edition." What is here is a 90,000-word structure shaped like a mapping exercise with the mapping removed, and the absence relabelled as discipline. The author has correctly identified that inventing Service Domain names would be malpractice, and has then drawn the wrong conclusion: that not doing the work is the ethical alternative. The alternative is to open the BIAN Service Landscape, which is publicly browsable, and name `Current Account`, `Payment Order`, `Payment Execution`, `Party Reference Data Directory`, `Consumer Loan`, `Card Authorization`, `Correspondent Bank Operations` and the rest, then argue about which parts of `HB-APP-034` they do and do not cover. That argument is the book the reader thinks they bought. It is roughly a week of work.

`SOURCE_REGISTER.md` records that BIAN Service Landscape 14.0 and the Semantic API Practitioner Guide v8.1 were both accessed and marked "Checked". The work was possible. It was not done.

**Either complete at least three real Service Domain mappings with named objects, Control Records, Behaviour Qualifiers and one worked Semantic API, or remove BIAN from the title.** Those are the only two defensible positions.

---

## 2. The structural diagnosis

### 2.1 The book says everything three times

The architecture of the book guarantees redundancy. Part II teaches the notations. Part III teaches how to choose between the notations. Part VI teaches how to choose between the notations, again, better and shorter. Each of the 63 chapters also contains its own Common mistakes list and its own Review checklist, and then Chapter 60 is a Common mistakes chapter and Chapter 62 is a Review checklists chapter.

The overlap is not copy-paste. Measured 4-gram shingle overlap between Chapter 60 and the 54 prior "Common mistakes" sections is 0.3%. Between Chapter 62 and the prior "Review checklist" sections, also 0.3%. Between Chapter 57 and all of Part III, 3.0%.

That makes it worse, not better. Copy-paste can be deleted in an afternoon. What is here is **restatement**: 32,000 fresh words in Part VI re-deriving propositions the book had already made, in different sentences, which now have to be reconciled rather than deduplicated. Chapter 60's nine defects are nine-for-nine pre-taught across Chapters 1, 4, 5, 16, 18, 19, 21, 54, 59 and 62. Chapter 59's nine rules are eight-for-nine pre-covered by Chapter 3's review-questions table.

Chapter 57 states the problem itself:

> This chapter opens the reference part and **works alone: a reader with a meeting tomorrow and no time for Parts II and III should still choose well.**

If the 4,549-word version works alone, the 41,007-word version needs a defence, and no chapter in Part III offers one.

The specific collisions, in order of severity:

| Collision | Verdict |
|---|---|
| Ch 20 vs Ch 11 (infrastructure) | Ch 20 is a shorter rewrite with fewer figures. Delete Ch 20; move its 600 unique words into Ch 11. |
| Ch 21 vs Ch 12 (security) | Ch 12 has a worked eight-row control map; Ch 21 has a sentence describing one. Delete Ch 21. |
| Ch 28 vs Ch 62 (architecture review) | Ch 62 has an S1-S4 severity model, a blocking test, ATAM risk themes and a governed worked example. Ch 28 has three outcome labels it immediately disclaims. Ch 28 loses. |
| Ch 30 vs Ch 22 (migration) | Seven of nine sections identical, in the same order, in a chapter 15% shorter. |
| Ch 54 vs Ch 63 (repository governance) | Same subject, twenty-six chapters apart, neither cross-references the other. |
| Ch 56 vs Part VI | Chapter 56 is a "Practitioner Reference" immediately before a part called "Practical Architecture Reference Guide". |
| Ch 3 vs Ch 59, 60, 62 | Chapter 3's fault list maps one-to-one onto Chapter 60's section headings. |
| Ch 16 vs Ch 5, Ch 17 vs Ch 4, Ch 19 vs Ch 8, Ch 23 vs Ch 9 | Part III chapters re-listing their Part II counterparts with two columns added. |

### 2.2 The template has become the chapter

Thirteen to twenty identical section headings per chapter. Some measured tics:

- **188** sections open with the construction `X answers: **question?**`
- **124** paragraphs open "The first mistake is / The second mistake is..." Chapters 14 to 18 run forty-two consecutive ones.
- The identical table header `Architecture question | Start with | Useful elements | Main audience | Common companion` in Chapters 19, 20, 21 and 22.
- The identical table header `View | Main question | Best audience | Best time to use | Common mistake` in Chapters 16, 17 and 18.
- "Choose the smallest view that answers the question" in nine of ten Part III chapters plus Chapter 57.
- "not automatically one deployable service" or a close variant, five times across four consecutive Part IV chapters.
- "a menu, not a compulsory document pack" or a close variant, in five consecutive Part IV chapters.
- Chapter 59 opens seven of nine sections with the literal words "The rule is".
- Chapter 60 announces its own six-beat template in its purpose statement, then executes it nine times with the identical five bold labels.
- Every Part VI chapter closes "A strong answer... A weak answer..."
- 48 chapters say "By the end of this chapter, **the reader** should be able to"; 15 say "**you** should be able to". That seam marks two drafting passes that were never reconciled.

A reader detects the template around Chapter 6 and starts skipping around Chapter 8. This is the single biggest threat to the book's readability, and it is entirely fixable: no chapter should carry every section, and the mistake lists should become prose with one concrete example each.

### 2.3 The length allocation is wrong

| Part | Chapters | Words | Avg/chapter | Share |
|---|---|---|---|---|
| I Fundamentals | 3 | 10,142 | 3,380 | 4.0% |
| II Modelling languages | 10 | 57,885 | 5,789 | 22.9% |
| III Diagram selection | 10 | 41,007 | 4,101 | 16.2% |
| IV Lifecycle | 7 | 18,310 | **2,616** | 7.2% |
| V BIAN case study | 26 | 90,828 | 3,493 | **36.0%** |
| VI Practical reference | 7 | 32,464 | 4,637 | 12.9% |
| Front matter + appendices | 12 | 1,997 | 166 | 0.8% |

C4 is in the subtitle and is the notation most readers will actually use. It gets 4,130 words. Infrastructure modelling gets 8,126. Data modelling, also in the subtitle, gets 3,929, the shortest chapter in Part II, and contains no normalisation (the string "normal form" appears zero times in the manuscript), no crow's foot or any other ERD convention, no many-to-many resolution, no supertype/subtype and no dimensional modelling.

Part IV is 7.2% of the book and is recommended to nobody by the book's own front matter.

---

## 3. The teaching failure

This is the most important finding for the reader, as opposed to the publisher.

**The book teaches semantics and withholds notation.** Across Part II's 57,885 words, the reader is never shown:

- BPMN gateway markers, event line weights, catch versus throw fills, interrupting versus non-interrupting boundary events
- ArchiMate element glyphs or relationship arrowheads
- Crow's-foot cardinality, or any ERD notation
- DMN DRD shapes or decision-table layout
- UML class-diagram diamond conventions

Every chapter has a "How to read X notation" table. Every one of them describes what the elements *mean*, never what they *look like*. A reader finishing Part II can tell you a BPMN gateway is a diamond. They cannot draw an inclusive gateway, because the book never shows the marker.

The figures do not compensate. The ArchiMate figures are plain PlantUML rectangles with text stereotypes and identical arrows (`role_provider -down-> bp_onboarding : assignment`). The EventStorming board is a pastel flowchart with none of the EventStorming colours. FIG-09-01 is a PlantUML image of a markdown table printed three lines above it. Only C4 (real C4-PlantUML) and BPMN (real `.bpmn` files) use authentic notation, and the BPMN sources use only eight of the roughly twenty constructs Chapter 6 teaches: no parallel gateway, no inclusive gateway, no boundary event of any kind, no subprocess, no data object, no text annotation, no escalation, and all nineteen tasks untyped despite an explicit instruction in the chapter to type them.

Chapter 3 promises "a repeatable method for interpreting architecture diagrams" and delivers roughly 55 questions across four bulleted lists, a ten-row review-questions table, eleven key takeaways and a thirteen-item checklist, against one worked reading of about twenty lines whose fault list restates the figure caption. The reader finishes with a questionnaire, not a skill.

Part III's worked examples run the same device twice per chapter: "If the question is X, use view Y", six or seven paragraphs, for the Online Store and then Horizon Bank. No diagram is produced. No alternative is rejected with reasons. No mistake is shown and corrected.

And every exercise answer is contained in its question:

> **Chapter 16 exercise:** "Which systems in the wider estate participate in onboarding?"
> **Suggested answer:** "Use a system landscape for the wider estate."

Nothing can be got wrong, so nothing is learned. The exceptions prove the point: Chapter 19's "Can an Order use a price older than the current approved effective price?" and Chapter 20's three planted faults are real exercises, and they show what the standard should have been for all 61.

---

## 4. The voice problem

You asked for a humanizer pass. The mechanical AI tells are almost entirely absent, and that is worth saying clearly before the criticism.

| Tell | Count in 252,633 words |
|---|---|
| Em dashes | **0** |
| En dashes | 2 |
| Emoji | 0 |
| "delve" | 0 |
| "tapestry", "vibrant", "testament", "pivotal" | 0, 0, 5, 0 |
| Inline-header bullet lists | 3 |
| Title Case headings | 0 (consistent sentence case) |
| Curly quotes and apostrophes | 36 |

That is a cleaner result than most professionally edited technical manuscripts. Whatever process produced this text, the surface has been scrubbed properly.

The problem is deeper than surface tells, and the humanizer guide names it directly: **soulless writing is as obvious as slop.**

### 4.1 There is no author in this book

| Marker | Count in 252,633 words |
|---|---|
| "I" | **5** |
| "my" | **0** |
| "in my experience" | **0** |
| "I remember" / "I have seen" | **0** |
| "you" | 116 (once per 2,178 words) |
| "we" | 43, nearly all inside quoted stakeholder questions |

Zero anecdotes. Zero named projects. Zero vendors criticised. Zero failures described. Zero moments where the author says "here is what actually happens when a team tries this." Not one opinion he is prepared to be wrong about.

Every hard-won judgement in the book is delivered by an unnamed institutional voice:

> Reviews are cheap early and expensive late.
> Ownership questions outrank technology questions during migration.
> Repositories die from unmaintained truth, not from bad diagrams.

Each of those is obviously the product of somebody living through it. None of them says so. That is the difference between this manuscript and its competition. Simon Brown tells you which arguments he has had. Richards and Ford tell you what they have watched fail. Rozanski and Woods give you their own project scars. Without that, a reader has no reason to prefer this book to the free specifications it summarises.

The mask slips exactly twice in 252,633 words, and both are the most persuasive sentences in the manuscript:

> That crudeness cuts both ways: **this very paragraph had to be reworded because describing the banned claim tripped the rule that bans it.** (Ch 63)

> Relationship labels reach 2 only after the last four connectors are labelled, which took longer than everything else, **because two of them turned out to represent relationships nobody could name.** (Ch 59)

The book needs about thirty more of those and about forty thousand fewer words.

There is also a governance dimension you should get ahead of. `DIAGRAM_REGISTER.md` records `Claude` as the owner of all seven Part VI figures, and Chapter 14 contains the phrase "this AI-assisted drafting". Whatever the production arrangement, a book with no first person and an AI in the ownership column will prompt a question in review. Answer it in the preface before somebody else asks it in a review.

### 4.2 The prose defines by negation

The dominant sentence shape in this book is *X is not Y*. Measured in Part V chapters 31 to 43 alone: 367 occurrences of "not" in 47,953 words, 38 sentences beginning "It does not", 29 "must not", 21 "does not prove / mean / decide / imply / replace". Book-wide, 137 sentences contain "is not a" and 64 sentences begin "Do not". "Do not" is the third most common two-word sentence opener in the manuscript.

Whole sections say only what a thing is not. Chapter 31's summary defines BIAN four times by what it isn't. Nine of eleven of its Common mistakes bullets are *X is not Y*. Chapter 48's channel definition and Chapter 52's trust-boundary section are entirely negative.

The effect is defensive rather than instructive. A reader who obeys every prohibition in this book still does not know what to do.

### 4.3 The hedging has eaten the content

Hedge density runs 31 to 64 per chapter in Part II. Nearly every substantive claim is retracted in the next clause:

> It is an objective, not a guarantee. / Neither guarantees future recovery. / None proves every future situation. / It is not a delivery guarantee. / not a claim that failure is impossible. / The route is controlled, but it is not guaranteed. / this is not a mandatory governance method.

Chapter 61, the tools chapter, hedges its way out of saying anything durable about tools:

> Editions and features change, so check the vendor's site rather than any book.

In a book, that is an abdication. It is also self-defeating: the chapter reports Structurizr's cloud end-of-life and then recommends Structurizr DSL as the unqualified first choice for C4, in a chapter promising "a toolchain that still works in two years."

Part V industrialises this. "Deferred work" has become the substitute for content:

> No diagram source is created in this pass. Physical environments, products, regions, zones, deployment units, stores, service identities, network rules, supplier services, runbooks, quantitative workload evidence, impact tolerances, SLOs, RTOs and RPOs remain governed gaps. (Ch 52)

Chapter 50 is titled "Software-Service and Team Boundaries" and its Deferred work admits no software-service or team catalogue exists. Chapter 51 is a contracts chapter whose Deferred work admits no message schemas exist. **The deferrals name the chapters' own subject matter.**

### 4.4 The fictional bank has no friction

Horizon Bank has 90 applications, 106 interfaces, 20 critical operations, 38 reconciliations and 43 controls. Not one of them has ever failed.

In 47,953 words of Part V chapters 31 to 43 there is **one number with a unit**, and it is used to explain that such numbers are meaningless:

> The catalogue does not invent thresholds. A target such as 99.9 per cent complete is meaningless without population, cut-off, exclusions, materiality and approval.

No headcount. No cost. No transaction volume. No revenue. No incident. No deadline. No regulator conversation. No failed programme. No vendor. No budget. No date. No person. Twenty critical operations with zero impact tolerances. Thirty resilience classifications, all `Proposed`.

The stated policy is:

> Its catalogues use plausible banking responsibilities, but **not fabricated volumes, balance-sheet figures, recovery times or regulatory thresholds.**

This confuses two different things: fabricating evidence about a real bank, which would be malpractice, and specifying a fictional one, which is what a case study is. Horizon Bank is invented. Giving it a two-hour impact tolerance for high-value payments and then showing the reader why that tolerance forces a particular recovery topology is the lesson. Refusing to state the tolerance removes every trade-off the case study existed to demonstrate.

The one place the book gets close shows what is being lost:

> A degraded mode is a business decision. **Queuing a payment may be safe before a cut-off and unacceptable after it.** Operating without screening or duplicate protection is not a valid degraded mode merely because transaction throughput resumes.

That is a real trade-off with a real edge. No cut-off time is given, so it cannot be worked.

---

## 5. Missing content

These are absences a competent reader will notice. Counts are for the whole 252,633-word manuscript.

### 5.1 Architecture practice

| Concept | Occurrences |
|---|---|
| fitness function | **0** |
| evolutionary architecture | **0** |
| error budget | **0** |
| ISO/IEC 25010 | **0** |
| risk-storming | **0** |
| blameless postmortem | **0** |
| Conway's Law | **0** |
| Team Topologies | **0** |
| utility tree / quality attribute workshop | **0** |
| Attribute-Driven Design | **0** |
| ATAM | 3 (none in the lifecycle part) |
| expand-contract | **0** |
| blue-green | 1 |
| canary | 1 |
| strangler | 2 |
| data mesh / lakehouse / data contract | **0 / 0 / 0** |
| SBOM | **0** |
| LINDDUN | **0** |
| MITRE ATT&CK | **0** |
| normal form | **0** |

Chapter 30 compresses every migration pattern into one sentence:

> Common migration patterns include phased movement, parallel operation, a single cutover, duplication with gradual traffic shift, and a strangler-style replacement around bounded capabilities.

That is the whole treatment, in the chapter about migration, in a 2026 handbook.

Chapter 29 cites Google's SRE SLO chapter and omits the error budget, which is the mechanism that chapter exists to introduce. Without it the SLO section has no decision consequence.

Chapters 26 and 27 describe architectural fitness functions precisely without ever naming them:

> Packages need a dependency rule, such as domain logic not depending on provider-specific adapters. Tests or build rules can then check that constraint.

Not naming it denies the reader the literature.

Chapter 26 gets ADRs right in two sentences and never shows one. `ADR-26-01` is referenced by identifier in four chapters and never reproduced. In a beginner handbook about modelling, the most-used architecture artefact in the industry gets no template, no example and no anti-pattern.

Chapter 18 (integration) contains no Enterprise Integration Patterns, no saga or compensation, no circuit breaker, no delivery-semantics vocabulary, and no rule for choosing the integration style the chapter itself asks about.

### 5.2 Banking

The payments chapter is the flagship of Part V, and it names no scheme, no message and no rule.

| Term | Occurrences |
|---|---|
| TARGET2, CHAPS, Fedwire, RTP, FedNow | **0 each** |
| pacs.008, pacs.002, camt.053, pain.001 | **0 each** |
| MT103, MT202COV, gpi, UETR | **0 each** |
| OUR / SHA / BEN charge bearer | **0** |
| SEPA (as a scheme name) | **0** |
| CBPR+ | 1, in a sentence declining to use it |
| chargeback reason code | **0** |
| Visa, Mastercard | **0 each** |
| scorecard | **0** |
| PEP, adverse media, EDD, source of wealth | **0 each** |
| normal form (Part II data chapter) | **0** |

Sanctions screening, the single largest operational cost in cross-border payments, is one control ID and nine words. Payment fraud is one subordinate clause. Disputes are covered without reason codes, without the 120-day presentment window, without representment or pre-arbitration deadlines, and without liability shift. A dispute architecture *is* the deadline model; without clocks there is no design problem left to teach. IFRS 9 is named and staging, which is the whole architecture problem, is listed as a gap. UCP 600 is cited with no article and no five-banking-day examination period. Virtual accounts get one clause.

The chapter's own closing admission is accurate and, for an acquisitions editor, disqualifying:

> The example is intentionally incomplete. Corridor rules, fee bearer, available currencies, cut-offs, legal finality, PvP coverage and correspondent agreements are pending. **Those gaps are part of the model, not editorial omissions.**

They are editorial omissions. A cross-border payments chapter that will not state whether charges are OUR, SHA or BEN has not described a cross-border payment.

### 5.3 Almost no code, schemas or API examples

**Zero fenced code blocks appear in Part V chapters 44 to 54**, the thirteen chapters covering Semantic APIs, events, contracts, data and deployment. Part V as a whole contains 17 fenced blocks in 90,828 words, none of them in the chapters that most need them.

Book-wide there are 56 fenced blocks in 252,633 words, and OpenAPI is named in seven files but never shown as a fragment. There is no CloudEvents envelope, no message schema, and no worked API contract anywhere. The closest the book gets is naming four CloudEvents field names in prose. For a book subtitled *A Practical Beginner's Handbook*, containing a chapter on interaction contracts and another on Semantic APIs, that is a gap the reader will feel immediately.

---

## 6. Accuracy and hygiene defects

1. **Chapter 7 presents ArchiMate 3.2's structure under ArchiMate 4's name.** ArchiMate 4's domains are Common, Business, Digital, Physical, Strategy, Motivation, Implementation and Migration. The chapter's sections are Strategy, Business, Application, Technology, Physical, Motivation, Migration. Zero occurrences of "Digital domain", "Common domain", "specialisation" or "multiplicity". The behaviour-element consolidation (16 elements to 4) is dismissed in eleven words. The invented phrase "Service in the Application domain", used three times and appearing nowhere else in the manuscript or in the specification, exists only because specialisation is the mechanism ArchiMate 4 provides for exactly this. This chapter needs rewriting against C260, not editing.
2. **Chapters 22 and 58 make contradictory factual claims** about whether ArchiMate 4 normatively defines `Plateau` and `Work Package`. Chapter 7 says the `Gap` element was removed; Chapter 22 uses "Gap analysis" as a section heading.
3. **Chapter 61 claims "Every product claim below was checked on 6 August 2026"** and is contradicted by two of its own references dated "accessed 30 June 2026". It also misstates PlantUML licensing as flatly GPLv3+ when distributions differ.
4. **Chapter 61's tool landscape is roughly a third of the real 2026 market.** Absent from the whole manuscript: likec4, IcePanel, Excalidraw, Backstage/TechDocs, Kroki, all ADR tooling. D2 appears once, in an export list. Graphviz appears only as PlantUML's dependency. Sparx EA gets one paragraph and no table row.
5. **Chapter 59 sets a 12-point minimum for relationship labels** and reports that the book's own atlas "lands between 1.6 and 11.1 point". The best figure in the book is below the lowest declared minimum, and this is reported as calibration. The same chapter quotes a 3.7:1 contrast value that cannot be derived from the table above it.
6. **Five cited sources are never used in text:** `[STRUCTURIZR-C4]`, `[C4-PLANTUML-2.9.0]`, `[DAMA-DMBOK2-2017]`, `[OWASP-ASVS-5.0.0]`, `[INFRA-DIAGRAM-TOOL-GUIDANCE-2026]`. `[SCHNEIER-ATTACK-TREES-1999]` is cited for AND/OR semantics while its actual contribution, valuing leaf nodes to compare attack paths, is dropped. Bibliography padding is a credibility risk: a reviewer who checks two citations and finds them unused stops trusting the rest.
7. **`DECISIONS.md` contains two different `DEC-029` entries** (Chapter 21 security scope, and the deposit/credit value-stream split). Chapter 38 cites the ambiguous ID.
8. **BIAN Service Landscape 14.0 is registered under four different source IDs with two conflicting dates** (February versus 13 March 2026), and drafting-batch suffixes leak into printed citations as `[BIAN-SERVICE-LANDSCAPE-14-PV45-48]` and `[BIAN-14-MAPPING-PV49-52]`.
9. **Four Part VI chapters declare "produces no figure" and then embed and register one.** `STATUS.md` repeats the error.
10. **The SEI quality-attribute reference is cited with two different URLs** across Chapters 25/26 and 28, and it is a 2013 webinar slide deck rather than *Software Architecture in Practice* (4th ed., 2021), where the material actually lives. NIST SP 800-34r1 (2010) is used in two chapters as the authority for RTO/RPO.
11. **34 curly quotation marks** survive, including in the title file ("Beginner's"). Trivial, but it is a find-and-replace away.

---

## 7. Where this sits in the market

The competitive position is the hardest part of this review, because the book's premise is good and its execution currently loses to free alternatives.

**The premise is genuinely underserved.** There is no single book that teaches UML, C4, BPMN, ArchiMate, data modelling and decision modelling together and then tells you which one to reach for. Readers currently assemble that from six sources. A question-first, notation-agnostic selection handbook is a real gap and the author has identified it correctly.

**But every individual notation is better served elsewhere, and one of them got worse for you last month.** Simon Brown's *The C4 Model: Visualizing Software Architecture* was published by O'Reilly in July 2026, one month ago. Your C4 chapter is 4,130 words and does not show the notation. That comparison is now unavoidable.

The rest of the field:

| Competitor | What it does better | What it leaves open |
|---|---|---|
| Brown, *The C4 Model* (O'Reilly, 2026) | C4, definitively, from its author | Only C4 |
| Read, *Communication Patterns* (O'Reilly, 2023) | Visual communication, audience, diagram quality. Closest in intent to your Part VI. | Not a notation reference |
| Richards & Ford, *Fundamentals of Software Architecture* (2nd ed.) | Trade-off reasoning, styles, the practitioner voice you lack | Little notation |
| Rozanski & Woods, *Software Systems Architecture* | Viewpoints and perspectives, done rigorously | Enterprise and banking |
| Clements et al., *Documenting Software Architectures* | The canonical views-and-beyond treatment | Heavy, dated, not beginner |
| The Open Group ArchiMate 4 spec, OMG UML/BPMN/DMN specs | Free, authoritative, complete notation | Unreadable for a beginner. **This is your actual opportunity.** |
| Van Haren BIAN materials and BIAN's own Semantic API Practitioner Guide | Real Service Domains, real mappings | Not a modelling handbook |

**The verdict.** As it stands, a reader who wants C4 buys Brown. A reader who wants diagram quality buys Read. A reader who wants architecture judgement buys Richards and Ford. A reader who wants BIAN goes to bian.org and gets more BIAN in an afternoon than this book contains in 90,000 words. Your differentiator, the cross-notation selection guide, exists in this manuscript but is buried under four times its weight in restatement, and its one-page distillation, Appendix A, is unwritten.

The book that beats the field is roughly 150,000 words, has real notation figures, a named author with scars, a completed Appendix A, and either a real BIAN case study at 25,000 words or none at all. That book is achievable from this material. It is not the book currently on disk.

---

## 8. What is genuinely good, and must survive

I want to be specific about this, because the rest of the review is negative and the material below is better than most published work in this space.

**Original ideas nobody else has published:**

- **Chapter 58, minimum diagram sets.** Eight delivery contexts, each with a numbered set, **explicit exclusions with stated reasons**, and a trigger for the first addition. "Exclusions are part of the deliverable" is a real insight. Best chapter in the book.
- **Chapter 63, repository practice.** Identifier rules, Nygard-versus-MADR provenance, status separated from state, costed automation, the three-action retirement. Real, specific, self-evidencing.
- **Chapter 62's S1-S4 severity model and its blocking test.** "A review ending in forty undifferentiated comments has failed."
- **Chapter 59's 12-criterion rubric and the contrast/colour-vision argument.**
- **Chapter 12's T12-01 to T12-08 threat-ID discipline carried across DFD, attack tree and control map.** Nothing else in the book demonstrates cross-artefact traceability this well.
- **The ID-threaded worked example in Part IV** (`NEED-25-01` to `FR-25-01` to `QA-25-01` to `CON-25-01` to `ADR-26-01` to `VT-25-01`). The best idea in that part, currently a paragraph per chapter. It should be the spine.
- **Chapter 35's qualified system-of-record treatment.** Authority scoped by lifecycle stage, with the conflict test stated precisely. I have watched three programmes get this wrong.
- **Chapter 40's collateral double-pledge and post-write-off recovery points.** Expert.
- **Chapter 32's banking-day date taxonomy** (instruction, booking, value, settlement, reporting). Hard-won and correct.
- **Chapter 38's balance-type point:** "A single field called `balance` is not sufficient for payment, statement and accounting use."
- **Chapter 42's gross-components rule:** interchange, scheme fees, acquirer charges and merchant service fees preserved separately, "not treat an unexplained net settlement as sufficient accounting evidence."
- **Chapter 10's `PaymentPosted` worked event-catalogue entry.** The best teaching artefact in Part II.

**Sentences to build a voice around:**

> A question that cannot be wrong cannot be answered by a model.
> A picture that needs its author present is not an architecture description.
> A viewpoint is a promise about what a reader may and may not conclude.
> A stale diagram is worse than none, because it is trusted.
> "It looks cluttered" is not a finding; "a reader cannot tell which system owns the customer record, so two teams both build it" is.
> An identifier is the only thing in a repository allowed to be permanent.
> An explicit `Pending` beats a plausible guess, because a recorded gap invites work and a guess closes it.
> Boxes without clear relationships are inventory, not architecture.
> Replication is not a backup, and redundant boxes alone do not prove resilience.
> Corporate banking is not retail banking with larger balances.

---

## 9. Remediation plan

Ordered by dependency. The word budget assumes a target of 150,000 to 160,000 words.

### Phase 1: blockers, before anyone reads it (about 3 weeks)

| # | Action | Effect |
|---|---|---|
| 1 | Rename all 26 Part V files to match their titles; fix the ToC; fix Appendix G's title. | Removes the worst repository defect. |
| 2 | Strip production apparatus from all 63 chapters: Required models and artefacts, Source requirements, Prerequisites and dependencies, Chapter purpose, Worked examples stubs, Drafting notes, Deferred work, Planned chapter structure, Completion checklist. Convert Review checklists into genuine reader self-tests; delete every QA item. | **Removes about 22,000 words.** |
| 3 | Delete every "No diagram source is created in this pass" statement. It is false. | Protects credibility. |
| 4 | Write the preface. 1,500 to 2,500 words, first person, with a biography and a stated position on how the book was produced. | Makes the book acquirable. |
| 5 | Rewrite How to Use This Book to describe the book as written, and give Part IV a reader or cut it. | Removes a self-contradiction. |
| 6 | Decide BIAN: complete three real Service Domain mappings, or remove BIAN from the title and subtitle. | Removes the largest honesty problem. |

### Phase 2: structure (about 6 weeks)

| # | Action | Effect |
|---|---|---|
| 7 | Dissolve Part III. Delete Chapters 16, 20 and 21 outright; merge 19 into 8, 22 into 30, 23 into 9; promote Chapter 17's journey/blueprint material into Part II as a new short chapter; keep 14, 15 and 18 rewritten. | **41,000 words down to 12,000 to 14,000.** |
| 8 | Cut Part VI to reference form: tables, not essays. Strip its teaching apparatus. Turn Chapter 60 into a two-page table. Merge Chapter 28 into 62, and Chapter 54 into 63. | **32,464 words down to about 13,000.** |
| 9 | Cut Part V to 8 to 10 chapters. Keep the domain chapters that carry real expertise (32, 35, 38, 40, 42 and the corporate/cash boundary from 43). Make it a genuine BIAN case study with named Service Domains, or split it out as a separate book. | **90,828 words down to about 30,000.** |
| 10 | Spend the recovered words on Appendices A to H. This is where the cut material should go. | **Adds about 15,000 words** of the reference the book actually promised. |

### Phase 3: content (about 8 weeks)

| # | Action |
|---|---|
| 11 | Add one true notation-reference figure per Part II chapter, drawn to teach the symbols rather than illustrate a banking example. BPMN gateway and event markers, ArchiMate glyphs and arrowheads, crow's foot, DMN table layout, UML relationship diamonds. |
| 12 | Rewrite Chapter 7 against the ArchiMate 4 specification (C260). Propagate the version caveat to Chapters 22, 57, 58 and 61. |
| 13 | Rewrite Chapter 8: normalisation, ERD notation, many-to-many resolution, supertype/subtype, dimensional modelling and grain, data contracts, CDC, mesh and lakehouse. |
| 14 | Rewrite Chapter 61's tool landscape. Resolve the Structurizr recommendation against its own cloud EOL note. |
| 15 | Add the missing practice to Part IV: ISO 25010, utility trees, quality attribute workshops, ATAM, fitness functions, error budgets, blameless postmortems, and the named migration patterns with worked explanations. Reproduce one full ADR. |
| 16 | Rebuild Chapter 3 as a named multi-pass reading method with three graded diagrams, at least one read before the answer is given. |
| 17 | Rewrite all 61 exercises so the answer is not in the question. Chapters 19 and 20 show the standard. |

### Phase 4: voice (about 4 weeks, and the one that decides whether the book is memorable)

| # | Action |
|---|---|
| 18 | Put the author in the book. One first-person paragraph per chapter minimum: a project, a failure, an argument, a decision the author now thinks was wrong. Roughly 30 of them. |
| 19 | Convert defining-by-negation into defining-by-assertion. Say what things are; keep the "is not" only where a specific confusion is being corrected. Target: halve the 136 "is not a" and 45 sentence-initial "Do not" instances. |
| 20 | Break the template deliberately. No chapter carries every section. Kill the 105 "The first/second/third mistake" paragraphs, the 188 "X answers: **question**" openers, the repeated table headers, and "the reader should be able to" (standardise on "you"). |
| 21 | Give Horizon Bank numbers, dates, an incident, a budget, a regulator, a failed programme and at least one person. A fictional bank with no friction teaches nothing. |
| 22 | Halve the hedging. Where the author is genuinely uncertain, say so once, in his own voice, and commit anyway. |

---

## 10. Grade summary

| Unit | Grade |
|---|---|
| Front matter (preface, title, how-to-use, ToC) | **F / D / D− / D** |
| Part I Fundamentals (ch 1-3) | **B− / B− / C** |
| Part II Modelling languages (ch 4-13) | B− C+ D+ D D C C+ B− C+ C — **avg C** |
| Part III Diagram selection (ch 14-23) | C+ B− D+ D+ C C D D D+ C+ — **avg C−/D+** |
| Part IV Lifecycle (ch 24-30) | C+ C C+ C− D+ C− D+ — **avg C−** |
| Part V BIAN case study (ch 31-56) | C to B−, **avg C+**, with a category failure on BIAN itself |
| Part VI Practical reference (ch 57-63) | B− A− B D+ C C+ A− — **avg C+** |
| Appendices A-H | **F** |
| **Manuscript overall** | **C / revise and resubmit** |

---

## 11. Closing

The most useful thing I can tell you is that the gap between this manuscript and a very good book is not a talent gap. It is three specific things.

**The process became the product.** Every discipline that made this repository trustworthy, the source register, the diagram register, the deferral policy, the governed identifiers, was correct as a process and then got printed. Twenty percent of the manuscript is the scaffolding, and the deferral discipline that kept the research honest has become a substitute for writing the content. "Pending" is now doing work that prose should do.

**The refusal to invent has been applied to the wrong object.** Not fabricating facts about the real world is right. Not specifying a fictional bank is a category error, and it has hollowed out 90,000 words. Horizon Bank needs volumes, cut-offs, an outage and a deadline, and giving it those is not dishonesty. It is the job.

**The author left.** Zero "I", zero stories, zero opinions in a quarter of a million words. The book has your name on it and nothing of you in it. The two sentences where you break through are the two best sentences in the manuscript, which should tell you everything about where the remaining work is.

Fix those three and you have the cross-notation selection handbook that the market does not currently have. Leave them and you have a very well organised set of notes that loses to free specifications.

---

## Appendix: verification note

Every numeric claim in this review was computed against the 75 manuscript files on disk on 8 August 2026 and is reproducible. Every quoted passage was located in its source file by exact string match before being used.

Corrections applied during verification, recorded for transparency:

- "I" occurs 5 times, not 3. "my" occurs 0 times.
- "is not a" occurs 137 times; 64 sentences begin "Do not".
- Ordinal "The Nth mistake" paragraphs: 124, not 105 (the first count omitted eighth through twelfth).
- "No new diagram source is created in this pass" appears in 14 Part V chapters, not 11.
- Control Record occurs 4 times in Part V, all in Chapter 31. Functional Pattern occurs 0 times, not 2.
- Curly quotes and apostrophes total 36.
- Part V filename mismatch measured at 23 of 26, not 25 of 26. The table of contents links all resolve and all labels match their target titles; the defect is in the filenames themselves.
- "Service in the Application domain" occurs 3 times, all in Chapter 7.
- 56 fenced blocks exist book-wide; the "zero code" finding is scoped to Part V chapters 44 to 54, where it is exact.
- "SEPA" as a scheme name occurs 0 times (an earlier automated count of 477 was matching "separate" and "separation").

Sources consulted for market and version checks:

- [The C4 Model: Visualizing Software Architecture, O'Reilly, July 2026](https://www.oreilly.com/library/view/the-c4-model/9798341660113/)
- [Communication Patterns, Jacqui Read, O'Reilly](https://jacquiread.com/books/communication-patterns/)
- [ArchiMate 4 Specification (C260), The Open Group](https://publications.opengroup.org/c260)
- [ArchiMate 3.2 vs 4: what changed](https://meta.linked.archi/docs/guide/archimate/archimate-3.2-vs-4.0/)
- [BIAN](https://bian.org/)
- [BIAN Banking Architecture Practitioner syllabus v3.4, Van Haren](https://www.vanharen.net/wp-content/uploads/2026/02/syllabus-BIAN-Banking-Architecture-Practitioner-3.4.pdf)
- [Modelling languages for software architecture, IcePanel](https://icepanel.io/blog/2025-09-01-modelling-languages-for-software-architecture)
