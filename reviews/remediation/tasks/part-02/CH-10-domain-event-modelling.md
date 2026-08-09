---
task_id: "CH-10-domain-event-modelling"
file: "manuscript/part-02-modelling-languages/10-domain-event-modelling.md"
part: "II"
phase: 2
current_words: 7126
target_words: 7000
grade: "C+"
passes: "Pass A, Pass B, Pass C, Rule 3, Rule 10"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-10-domain-event-modelling: Domain and Event Modelling

**File:** `manuscript/part-02-modelling-languages/10-domain-event-modelling.md`
**Now:** 7126 words, grade C+. **Target:** 7000 words.
**Run:** Pass A, Pass B, Pass C, Rule 3, Rule 10
**Part's exclusive job:** Teach the notation. Symbols, glyphs, arrowheads, markers, and how to draw one from a blank page.

## Verdict from the review

Contains **the best teaching artefact in Part II**: the worked `PaymentPosted` event-catalogue entry, fully populated with ownership, CloudEvents type, classification, retention, replay policy, compatibility rules, correlation, causation and ordering guarantee. That is what the whole book should look like. The runtime concerns table is likewise better than most DDD books manage. The EDA / Event Sourcing / CQRS separation is correct and clearly argued.

Then it commits Chapter 6's crime. **It teaches EventStorming without teaching EventStorming.**

Line 251 effectively refuses: "Avoid treating EventStorming as a formal publication notation. Colours and layout conventions are useful, but the method is a workshop approach rather than an Object Management Group style standard."

The colours *are* the method. Orange domain event, blue command, lilac policy, large yellow aggregate, pink external system, small yellow actor, red hot spot, green read model. Brandolini's whole design is that colour carries semantics so a room of non-technical people can participate without a legend. The chapter names every one of these concepts and gives no colour. FIG-10-03's source confirms it: pastel PlantUML rectangles with `<<Command>>` and `<<Event>>` stereotypes. It is a flowchart wearing an EventStorming label.

The workshop mechanics are absent too: no paper roll on a long wall, no unlimited modelling space, no chaotic exploration phase, no enforcing-the-timeline phase, no pivotal events, no swimlanes, no red-sticky hot-spot protocol. The chapter states at line 224 that EventStorming answers "what do people disagree about?" and never explains the device that captures disagreement.

## What to fix

1. **Notation plate FIG-10-00:** the EventStorming sticky colour key, with a text label on every sticky type so colour is not the only carrier of meaning.
2. **Redraw FIG-10-03** with the real colours and layout.
3. **Add workshop mechanics:** the wall, unlimited space, chaotic exploration, enforcing the timeline, pivotal events, swimlanes, the hot-spot protocol. Add Brandolini's three formats (big picture, process level, design level).
4. **Add EventStorming to bounded-context derivation.** This is the actual reason architects run these sessions and it is absent.
5. **Strengthen tactical DDD.** Aggregates get five sentences and no worked boundary decision, and 'how big should an aggregate be' is *the* question in tactical DDD. Add Vernon's aggregate design rules: reference other aggregates by identity, one aggregate per transaction, eventual consistency between aggregates.
6. **Draw the context map.** FIG-10-02 is described in prose only. Show the standard U/D upstream-downstream annotation.
7. **Add the outbox pattern.** The chapter's own `PaymentPosted` example silently has the dual-write problem and the standard solution is not mentioned. Add saga and process manager, and schema registry.
8. **Name Event Modeling** (Adam Dymitruk) in one paragraph. It is frequently confused with EventStorming and the reader will meet both.
9. **Say more about event versioning** than 'add optional fields only in minor versions'.
10. **Split or tighten.** 7,126 words covering domain modelling, strategic DDD, tactical DDD, EventStorming, EDA, Event Sourcing/CQRS and event catalogues. Under the no-deletion strategy, keep it as one chapter but cut the glossary-grade strategic DDD material to make room for the workshop mechanics and aggregate rules.
11. **Reconcile with Chapter 8.** Both model the same payment data in different vocabularies with only a pointer between them.
12. **Eleven ordinal mistakes**, running to 'The eleventh mistake is...'. Twelve `answers:` openers. Sixty-four hedge words, the highest in Part II. Four uses of 'you'. Apply Rules 7, 9 and 11 hard here.
13. **The review checklist is 23 items** and includes '`PaymentScreeningCompleted` is used consistently as the payment-screening event', an artefact of a previous editing pass, and 'Terminology, link, structure, diagram-register and word-count checks pass'. Rule 5 applies: maximum 8 reader-facing items.
14. **Rule 10:** move `Accessibility text:` paragraphs out of the body.
15. Delete 'Do not overuse this pattern' at line 271. Keep line 115, which is good.
16. Rule 12: first-person passage. Hook: an EventStorming session that surfaced a disagreement nobody knew existed.

## Definition of done

- [ ] FIG-10-00 colour key exists and FIG-10-03 uses the real conventions.
- [ ] Workshop mechanics, three formats and hot-spot protocol are taught.
- [ ] Aggregate design rules present; context map drawn with U/D notation.
- [ ] Outbox pattern present.
- [ ] Ordinal mistakes at zero; review checklist at 8 items or fewer.
- [ ] Word count does not exceed 7,000.

## Do not

- **Do not touch the `PaymentPosted` catalogue entry or the runtime concerns table.** They are the best material in Part II.
- Do not delete the EDA / Event Sourcing / CQRS separation.
