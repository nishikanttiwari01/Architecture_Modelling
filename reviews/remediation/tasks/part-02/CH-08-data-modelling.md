---
task_id: "CH-08-data-modelling"
file: "manuscript/part-02-modelling-languages/08-data-modelling.md"
part: "II"
phase: 2
current_words: 3929
target_words: 7000
grade: "D"
passes: "major expansion, Pass A, Pass B, Pass C, Rule 3"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-08-data-modelling: Data Modelling

**File:** `manuscript/part-02-modelling-languages/08-data-modelling.md`
**Now:** 3929 words, grade D. **Target:** 7000 words.
**Run:** major expansion, Pass A, Pass B, Pass C, Rule 3
**Part's exclusive job:** Teach the notation. Symbols, glyphs, arrowheads, markers, and how to draw one from a blank page.

## Verdict from the review

The shortest chapter in Part II, on a subject in the book's subtitle, with the largest hole. Nothing in it is wrong. It is accurate the way a table of contents is accurate.

**Normalisation does not appear.** The string "normal form" occurs **zero times in the entire 252,633-word manuscript.** The string "normalis" occurs once in Part II, in Chapter 4's comparison table, pointing the reader *to* Chapter 8. Chapter 8 never mentions it. Not 1NF, 2NF, 3NF, BCNF, not denormalisation, not the trade-off.

**ERD notation does not appear.** No crow's foot, no Barker, no IE, no Chen. The chapter gives five prose statements of cardinality ("One Customer may place zero or more Orders") and never shows that `zero or more` is drawn as a circle plus a crow's foot. A reader who finishes cannot read an ERD produced by anyone else's tool.

**Many-to-many resolution is not taught.** The single most common practical ERD task. `Order Line` in FIG-08-02 *is* an associative entity and the chapter never says so.

`[DAMA-DMBOK2-2017]` is cited and never used in the body. **Zero uses of "you" in the entire chapter**, the most impersonal in the book. Thirteen `answers:` openers, the highest density in Part II.

## What to fix

1. **Notation plate FIG-08-00:** crow's foot with optionality, drawn, with the IE and Barker variants noted side by side.
2. **Add normalisation.** 1NF, 2NF, 3NF with one worked table each, BCNF named, and denormalisation with the trade-off stated. This is non-negotiable for a chapter with this title.
3. **Add many-to-many resolution** with `Order Line` as the worked example, since the figure already contains it.
4. **Add:** weak entities and identifying relationships; supertype and subtype (which matters enormously for the Party / Customer / Beneficial Owner example the chapter itself raises); surrogate versus natural keys beyond the one-line mention; composite keys; referential integrity and cascade behaviour.
5. **Add dimensional modelling.** Star schema, fact and dimension, grain, slowly changing dimensions. This is the notation the reader will meet the moment they touch the 'Enterprise Data Platform' the chapter keeps referencing.
6. **Add the 2026 topics the chapter has no position on:** data contracts, change data capture, data mesh, lakehouse and medallion, data vault named, schema evolution and migration. The chapter's newest substantive idea currently stops around 2015.
7. **Follow through on line 99.** 'a document store or a graph database' is a name-drop with zero follow-up. Either model one or cut the sentence.
8. **Use DMBOK in the body or drop the citation.**
9. **Exploit the three-level figure set.** Four of six figures show the same online-store data at conceptual, logical and physical levels, which is the right teaching idea and is unexploited: the prose never compares the three side by side to show what was *added* at each step. Add that comparison.
10. **Resolve the overlap with Chapter 10.** Both chapters model the same payment data with different vocabulary and neither reconciles them. Chapter 8 owns data structure; Chapter 10 owns events and domain boundaries. Add one paragraph reconciling the vocabularies.
11. **Move the DFD section.** Chapter 12 reuses DFDs for threat modelling and has to re-explain them. Chapter 8 keeps a short definition and the notation; Chapter 12 cross-references rather than re-teaching.
12. **Add an exercise that requires the reader to draw an ERD.** There is currently none.
13. Rule 9: this chapter has zero instances of 'you'. Fix throughout.
14. Rule 12: first-person passage. Hook: two systems that both called something a 'customer'.

## Definition of done

- [ ] Normalisation 1NF to 3NF is taught with worked examples.
- [ ] FIG-08-00 crow's-foot plate exists.
- [ ] Many-to-many resolution, supertype/subtype and dimensional modelling are present.
- [ ] Data contracts, CDC, mesh and lakehouse have a position.
- [ ] DMBOK is cited in the body or removed.
- [ ] At least one exercise requires drawing an ERD.
- [ ] Chapter is at least 6,500 words.

## Do not

- Do not turn this into a database design textbook. The ceiling is what an architect needs to read and review a data model.
- Do not delete the Party / Customer / Beneficial Owner material. It is genuinely useful banking content.
