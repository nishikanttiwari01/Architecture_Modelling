---
task_id: "CH-27-detailed-design-implementation"
file: "manuscript/part-04-architecture-lifecycle/27-detailed-design-implementation.md"
part: "IV"
phase: 2
current_words: 2307
target_words: 3400
grade: "C-"
passes: "Pass A, Pass B, Pass C, Rule 7, Rule 11"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-27-detailed-design-implementation: Detailed Design and Implementation

**File:** `manuscript/part-04-architecture-lifecycle/27-detailed-design-implementation.md`
**Now:** 2307 words, grade C-. **Target:** 3400 words.
**Run:** Pass A, Pass B, Pass C, Rule 7, Rule 11
**Part's exclusive job:** Named methods that exist nowhere else in the book, tied to the NEED -> FR -> QA -> CON -> ADR -> VT spine.

## Verdict from the review

**Part IV's problem is that it re-indexes Parts II and III by lifecycle stage instead of adding method.** It is the shortest part in the book (18,310 words, 2,616 per chapter against 5,789 in Part II) and `how-to-use-this-book.md` recommends it to nobody.

The fix is not compression. It is **named methods that exist nowhere else in the book.** These are all currently absent from the entire 252,633-word manuscript:

| Concept | Occurrences book-wide |
|---|---|
| fitness function | **0** |
| evolutionary architecture | **0** |
| error budget | **0** |
| ISO/IEC 25010 | **0** |
| risk-storming | **0** |
| blameless postmortem | **0** |
| Conway's Law | **0** |
| utility tree / quality attribute workshop | **0** |
| Attribute-Driven Design | **0** |
| expand-contract | **0** |
| ATAM | 3, none in Part IV |
| TOGAF ADM | 7 files, **none in Part IV** |

**The spine.** Part IV's best idea is the ID-threaded worked example carried across five chapters: `NEED-25-01 -> FR-25-01 -> QA-25-01 -> CON-25-01 -> ADR-26-01 -> VT-25-01`. It is currently a paragraph per chapter. **Make it the spine of the whole part.** Every chapter picks the thread up where the last one left it and hands it on.

---

**The thinnest chapter in the book (2,307 words) covering the widest ground.** No artefact is reproduced.

The contract and event material is good: OpenAPI 3.1.1 and AsyncAPI 3.1.0 versions are current, *"A broker may deliver a message more than once"* is right, and *"`PaymentOutcomeRecorded` should be an event about something that happened, not a disguised request named `ProcessPayment`"* is exactly right.

But OpenAPI is named in seven files across the book and **never shown as a fragment**. There is no CloudEvents envelope, no message schema, no HTTP path, no JSON anywhere in the chapter. The Kubernetes citation supports one sentence.

## What to fix

1. **Show the contracts.** A real OpenAPI fragment for one Horizon Bank operation. A real CloudEvents envelope for `PaymentPosted`, reusing Chapter 10's catalogue entry so the two chapters visibly connect. A real AsyncAPI channel definition. Fenced, with language identifiers, per `STYLE_GUIDE.md`.
2. **Name fitness functions.** The chapter already describes one: *"Packages need a dependency rule, such as domain logic not depending on provider-specific adapters. Tests or build rules can then check that constraint."* Name it, cite the literature, and show a second example.
3. **Add evolutionary architecture** as the frame these belong to.
4. **Add** how a detailed design artefact is kept in step with the code it describes, which is the real problem at this stage and is untreated.
5. **Carry the spine.** `ADR-26-01` becomes implementation constraints here; `VT-25-01` becomes a test.
6. Delete the 'not a mandatory document pack' disclaimer and the two microservice-warning repetitions.
7. Rule 12: first-person passage. Hook: a contract that was agreed in a meeting and never written down.

## Definition of done

- [ ] At least three real, fenced contract artefacts appear.
- [ ] Fitness functions and evolutionary architecture are named.
- [ ] Word count at least 3,200.
- [ ] The spine is carried.

## Do not

- Do not re-index Parts II and III by stage. Cross-reference and move on.
- Do not add another 'this is a menu, not a compulsory document pack' disclaimer. Chapter 24 keeps the only one (Rule 7).
