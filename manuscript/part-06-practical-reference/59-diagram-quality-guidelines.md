---
title: "Diagram Quality Guidelines"
chapter: 59
part: "part-06-practical-reference"
status: "Ready for Author Approval"
author: "Nishikant Tiwari"
last_updated: "2026-08-06"
---

# 59. Diagram Quality Guidelines

## Chapter purpose

Replace "this diagram looks fine" with a judgement that can be reproduced, disputed and repeated after a change. This chapter turns nine familiar pieces of diagram advice into rules with a threshold and a measurement, or, where no measurement exists, a named reviewer question.

## Reader outcomes

By the end of this chapter, you should be able to:

- state the rule behind each common diagram complaint in a form a reviewer can check;
- separate what can be measured from what needs judgement, and record both honestly;
- apply the contrast, colour-redundancy and text-size rules that keep a figure usable in greyscale and for readers with colour vision deficiency; and
- score a figure with a rubric, turn the score into a publish, revise or split decision, and write an equivalent standard for your own repository.

## Prerequisites and dependencies

Chapter 57, *How to Choose the Right Diagram*, and Chapter 58, *Minimum Diagram Sets*, decide which figures should exist. This chapter asks whether each figure is good enough to publish. Chapter 61, *Modelling Tools and Diagrams as Code*, supplies the toolchain that automates several checks below.

## Required models and artefacts

This chapter produces no figure. It produces four artefacts a team should hold instead: a written diagram standard with numeric thresholds, a legend convention, a review ledger with one row per figure, and an automated check that measures the exported file.

## Worked examples

The Simple Online Store supplies the small failures, using Web Application, API Application, Order Database, Notification Worker, Payment Provider System and Delivery Partner System. Horizon Bank supplies the realistic ones, using `HB-APP-033` Payment Initiation Service, `HB-APP-034` Payment Orchestration, `HB-APP-035` Payment Routing and Clearing, the interface `HB-INT-015`, the control `HB-CTRL-14` and `HB-EXT-003` Immediate Payment Network.

## Source requirements

Contrast and colour requirements come from the W3C Web Content Accessibility Guidelines 2.2, cited by success-criterion number and level. Prevalence figures come from the United States National Eye Institute and from Okabe and Ito. View and viewpoint vocabulary follows ISO/IEC/IEEE 42010, and notation conformance is referred to the Object Management Group, The Open Group and the official C4 documentation. The rubric and thresholds are author guidance.

## One purpose per diagram

A figure that answers several questions cannot be called wrong, because for any objection there is some other question it was apparently answering. Quality becomes untestable.

The rule is one question per published figure, written as one interrogative sentence, plus one named audience and a caption stating what the figure shows and one thing it omits. ISO/IEC/IEEE 42010 supplies the vocabulary: question and audience are the viewpoint, the figure is the view.

Check it by giving the figure to a reviewer without the caption and asking them to write the question it answers; disagreement about the subject of that sentence is a failure, not an opinion. Scope creep cannot be measured, so ask which element could be deleted without changing the answer. Each one is a second question.

Before: Horizon Bank drew the stages of `HB-PROC-04` Execute and Settle Payments, three payment applications, an interface, a control and the hosting behind each on one canvas, and four reviewers described its purpose four ways. After: three linked figures, one question each.

## Consistent abstraction

When a deployable unit sits beside a class, or a Level 1 process family beside a keystroke, readers treat the two as peers and reason about them as peers.

The rule is one level of detail per figure, plus at most one level of surrounding context, visibly marked. A C4 container view shows containers and the systems around them, not code-level elements. A figure built from Horizon Bank Level 2 processes does not carry a Level 1 family as a peer box.

The check is an element inventory: tag every element with its catalogue level and count distinct levels. Two is the maximum and the second must be marked as context; three or more is a defect unless the specification explains the mix.

Before: an Online Store container view showed the four containers plus an order-repository class and a table list, so every review became a schema debate. After: the four containers, with Payment Provider System and Delivery Partner System as marked external context.

## Clear boundaries

A reader who cannot tell what is inside the system, what the bank owns and what belongs to someone else will assume more control than the organisation has.

The rule: every figure has exactly one primary boundary, carrying a name and a kind such as system, application, organisation unit, legal entity, trust zone or jurisdiction. Every element outside carries the external cue defined in the legend, and every connector crossing it is labelled.

Three counts must be zero: containers with no label, elements enclosed by no boundary and not marked external, and unlabelled crossings. Where a governed catalogue exists, each element's scope must also match its recorded scope, because placing a group-scope application inside a country-scope boundary is a factual error, not a layout preference.

Before: a figure placed `HB-APP-035` beside the clearing network with no boundary, and a reader concluded the bank operated the network. After: the bank's applications sat inside `Horizon Bank payment execution (application scope)`, and `HB-EXT-003` sat outside in a dashed container labelled `External network`.

## Relationship labels

An unlabelled arrow is read as whichever relationship the reader already expects: calls, sends, depends on, owns, replaces. Different readers leave with different architectures.

The rule is that every connector carries a label naming the interaction, and every line pattern and arrowhead means exactly one thing, defined in the legend. A bidirectional arrow is allowed only where the relationship is genuinely symmetric. A good label survives being read aloud as a sentence: source, label, target.

Coverage is measurable: count connectors, count non-empty labels, require 100 per cent, and allow no pattern two meanings. Direction is the one property no measurement settles, and this book's Part V review records it as such, reading `Pass` only for figures a reviewer opened. Ask instead who initiates, who depends, and who would notice first if the other end disappeared; if those answers disagree, one arrow is carrying three relationships.

Before: unlabelled arrows to Order Database and Payment Provider System. After: `reads and writes order records in` and `requests payment authorisation from`, which showed that only the second was blocking.

## Legends and notation

Once shape, colour or line pattern carries meaning, an undocumented encoding forces every reader to reverse-engineer the author's intent, and most guess wrong without knowing they guessed.

The rule works both ways. Every encoding used in the figure appears in the legend, and every legend entry appears in the figure, naming the semantic role in words rather than showing a swatch alone. A figure claiming a standard notation must be valid in it; a figure borrowing notation informally must say in its caption that it is an explanatory sketch.

The check is a two-way set comparison of encodings against legend entries, and both differences must be empty. Conformance is a separate check with a separate tool: a modelling tool with semantic validation reports an invalid UML or BPMN construct, and a drawing tool does not. The official C4 documentation leaves the visual notation open, so a C4 figure needs its own legend.

Before: a transition figure used dashed lines for asynchronous messaging in one half and planned connectivity in the other, and reviewers argued about whether a planned link existed. After: dashed meant asynchronous and dotted meant planned, both named in the legend.

## Colour and accessibility

### How colour vision deficiency changes what a figure says

Colour is the first encoding most authors reach for and the least reliable one they have. It disappears in a greyscale print, a photocopy, a badly calibrated projector, and for a substantial share of readers under any conditions.

The United States National Eye Institute reports that about 1 in 12 men have colour vision deficiency, that red-green deficiency is the most common form, that blue-yellow deficiency also occurs and that complete colour vision deficiency is rare. That page gives no figure for women, so this book states none. Okabe and Ito, both protanopes, report red-green deficiency in roughly one in twelve Caucasian males, one in twenty Asian males and one in twenty-five African males.

For a red-green deficient reader, saturated red, orange, brown and mid green converge towards similar warm tints, so an amber control box beside a red exception box can read as one colour. Okabe and Ito therefore prefer vermilion to pure red, warn against yellow-green pairings, combine colour with shape, position and pattern, and state colour names wherever readers will use them.

### The thresholds, and where they normatively apply

The Web Content Accessibility Guidelines 2.2 are a W3C Recommendation, published on 5 October 2023 and updated on 12 December 2024.

| What is measured | Success criterion | Level | Requirement |
|---|---|---|---|
| Text and images of text, normal size | 1.4.3 Contrast (Minimum) | AA | At least 4.5:1 |
| Large-scale text, meaning at least 18 point or 14 point bold | 1.4.3 Contrast (Minimum) | AA | At least 3:1 |
| Text and images of text, normal size | 1.4.6 Contrast (Enhanced) | AAA | At least 7:1 |
| Large-scale text | 1.4.6 Contrast (Enhanced) | AAA | At least 4.5:1 |
| Parts of graphics required to understand the content, and information identifying interface components and states | 1.4.11 Non-text Contrast | AA | At least 3:1 against adjacent colours |
| Information conveyed by colour | 1.4.1 Use of Color | A | Colour is not the only visual means of conveying information, indicating an action, prompting a response or distinguishing a visual element |

The exceptions matter as much as the numbers: incidental text, logotype text and inactive components are exempt from the contrast criteria, and 1.4.11 exempts graphics whose particular presentation is essential to the information conveyed.

Be honest about scope. WCAG governs web content normatively, and a printed figure is not web content, so adopting 4.5:1 for figure text is an author decision rather than conformance. It is well-founded, because the guidelines publish their reasoning: 4.5:1 is a 3:1 base multiplied by 1.5 to compensate for the contrast-sensitivity loss at roughly 20/40 acuity, described there as typical for readers around age 80.

### Why a high contrast ratio does not make a palette accessible

The contrast ratio is `(L1 + 0.05) / (L2 + 0.05)`, where `L1` and `L2` are the relative luminances of the lighter and darker colour. That is a lightness comparison, so two colours of identical lightness and different hue score close to 1:1. A palette can pass every contrast threshold and remain unusable, because contrast measures the wrong property for colour vision deficiency. This book's Part V palette shows it, measured from the declared values:

| Semantic role | Accent | Light fill | Text | Text on fill | Accent on white |
|---|---|---|---|---|---|
| Business | `#1F4E79` | `#D9E7F5` | `#0B1F33` | 13.3:1 | 8.7:1 |
| Application | `#007C83` | `#D9F0F0` | `#073C3F` | 10.2:1 | 5.0:1 |
| Control | `#B36B00` | `#FFF0CC` | `#4D2C00` | 11.1:1 | 4.2:1 |
| Information | `#6B4C9A` | `#ECE4F4` | `#2F1D45` | 12.3:1 | 6.7:1 |
| External or context | `#5F6368` | `#ECEFF1` | `#25282B` | 12.8:1 | 6.1:1 |
| Exception | `#B3261E` | `#F8DDDA` | `#4A0D09` | 12.1:1 | 6.5:1 |

Every text-on-fill value clears the 7:1 enhanced threshold, and every accent clears the 3:1 threshold that 1.4.11 sets for graphical objects, against white and against its own fill, where the lowest value is 3.7:1. On the contrast measure the palette is comfortable.

Now measure the fills against each other. Contrast between any two of the six light fills ranges from 1.02:1, business against information, to 1.14:1, control against exception. They are pale tints of nearly identical lightness, so in greyscale they become six indistinguishable washes: a reader with typical colour vision sees six categories, a monochrome printer shows one. The difference between an application and a control is carried entirely by hue, which is why the palette also demands a non-colour cue for every role.

### The rule, the measurement and the review question

1. Every semantic role carries at least one non-colour cue: a stereotype or role word in the label, a distinct shape, a labelled boundary, or a legend-defined line pattern.
2. Every text run reaches 4.5:1 against the fill behind it, or 3:1 where the placed text is 18 point or larger, or 14 point bold.
3. Every border, connector, arrowhead or marker needed to understand the figure reaches 3:1 against what is adjacent to it.

Automate rules two and three. Parse the exported SVG, pair each text run with the smallest filled shape containing its centre point, compute the ratio, report the lowest value per figure, and fail the build below the threshold. As calibration, this book's Part V atlas records a lowest measured value of 10.2:1 across 57 figures.

Rule one cannot be measured, so use review questions. Convert the figure to greyscale and ask a reader who has not seen it to name each role; any role they cannot name was carried by colour alone. Then read the legend aloud, because an entry that is a swatch with no role word fails the redundancy rule whatever the figure does.

Placed text size is the other accessibility property mistaken for taste. If the canvas is `W` by `H` units and the live figure area is `w` by `h` inches, the placed point size of the smallest text is `smallest_text_units × min(w / W, h / H) × 72`. This book's palette sets 18 point titles, 14 point element labels and 12 point relationship labels; its own atlas, against a two-page live area of 10.0 by 7.0 inches, lands between 1.6 and 11.1 point. The remedy is to reduce scope or split the view, never to shrink the type.

Before: a control view separated a preventive control from a rejected outcome only by amber against red, and photocopied both read as pale grey. After: the exception box gained the heavy exception border and a label beginning `Rejected`.

## Naming

When one application appears as `CIAM` in one figure, `Customer IAM` in another and `Identity Service` in a third, impact analysis stops working and nobody notices, because each figure is internally consistent.

The rule is that every label is either an exact name from a governed catalogue, shown with its identifier, or is visibly marked as illustrative. No abbreviation is introduced inside a figure, structural elements take noun phrases, process steps take verb phrases, and no label encodes the tool, vendor or team that owns the element this year.

Automate it: extract every identifier-shaped token from the export and set-difference it against the catalogue. The check this book runs matches every `HB-` identifier against the Horizon Bank catalogues, and all 57 Part V figures name only governed identifiers. A second pass allows one name string per identifier. Two review questions cover the rest: could a stranger to the team find this element from the label alone, and does the label describe a responsibility rather than a product?

Before: a box labelled `CIAM`. After: `HB-APP-008 Customer Identity and Access Management`.

## Versioning

A diagram with no date and no state is treated as current forever. Target views are the dangerous case, because a target read as current describes a bank that does not exist.

The rule is five fields on every published figure: a stable identifier, a version, a date, a named owner and an architecture state of current, transition or target. Editable source lives in version control and the export is generated from it, never hand-corrected. A superseded figure is marked and retained rather than deleted.

The checks should gate the build. Every export has a register row and every register row an export, checked both ways, and regenerating every export from source reproduces the committed files. Any difference means somebody edited an artefact instead of its source. The question no check replaces is whether the state is truthful, so ask the owner what evidence supports the `Current` label. Chapter 30, *Change and Migration*, explains why the transition state is usually the one missing.

Before: a payment landscape circulated for a year as a screenshot in a slide deck, and two teams planned against a version already revised. After: an identifier, version 3, a date, the accountable owner and the state `Target`.

## Reviewability

"Looks good" survives no challenge, transfers to no successor and tells you nothing once the figure changes.

Every review should record, per figure, each check, the value observed and the outcome, and should classify each check as measured or judged. Eight properties are measured from the export: clipped text, labels wider than their element, connector labels covering other text, overlapping elements, crossings, lowest contrast, smallest placed point size and identifier validity. Four are judged, with a named reviewer and a render: arrow direction, caption agreement, whether the figure answers its question, and whether colour is redundant.

A review is complete when every figure has a row, every measured column carries a value rather than a word, and every `Not assessed` carries a reason. Sampling is legitimate if declared: judging twelve of fifty-seven figures for arrow direction is defensible when the twelve cover the notation families.

Score each criterion 0, 1 or 2, out of 24.

| Criterion | 0 points | 1 point | 2 points | Evidence |
|---|---|---|---|---|
| Stated question | None stated | Implied by the title | Question and audience in specification and caption | Specification |
| Single purpose | Two unrelated questions | One plus incidental content | One question, the rest linked | Deletion test |
| Abstraction | Three levels, unexplained | Two levels, unexplained | One level plus marked context | Elements tagged by level |
| Boundary clarity | None drawn | Unlabelled or untyped | Named and typed, externals marked, crossings labelled | Three zero-counts |
| Relationship labels | Under 80 per cent | 80 to 99 per cent | 100 per cent, one meaning per pattern | Connector counts |
| Legend completeness | No legend | Encoding unexplained or unused | Legend and figure agree, roles named in words | Two-way comparison |
| Text contrast | Below the threshold | 4.5:1 to 7:1 | 7:1 or higher | Lowest measured ratio |
| Colour redundancy | A role carried by colour alone | Most roles have a second cue | Every role has a named non-colour cue | Greyscale read-back |
| Placed text size | Below 9 point | Below the declared minimum | At or above the declared minimum | Placed size calculation |
| Naming | A label untraceable and unmarked | Inconsistent name forms | All identifiers validated, one form each | Set difference |
| Provenance | No metadata | Some fields | All five fields agree with the register | Register cross-check |
| Review evidence | Outcome without evidence | Some checks recorded | Every check with value and outcome, measured separated from judged | Ledger row |

Publish at 20 or above with no criterion scoring 0. Revise between 14 and 19. Below 14 the figure usually needs splitting rather than repairing, because low scores cluster on purpose, abstraction and boundary, and those three are one defect seen from three angles.

## Worked example

Horizon Bank submits a payment execution figure showing `HB-APP-033`, `HB-APP-034`, `HB-APP-035`, the interface `HB-INT-015`, the control `HB-CTRL-14`, `HB-EXT-003` Immediate Payment Network and the hosting behind two applications.

It scores 11 of 24. Three criteria score 0: single purpose and abstraction, because deleting the hosting elements would not change any payment-flow answer and nothing marks the level mix, and colour redundancy, because the rejected-payment box differs from the preventive control box only in hue. Six score 1: no stated question, a boundary labelled only `Payments` with the clearing network inside it, 86 per cent label coverage, dashed connectors carrying two meanings, 10.2 point placed text against a 12 point floor, and thin provenance and review evidence. Text contrast and naming score 2, at a lowest measured 11.4:1 and full identifier validity.

Five repairs raise six criteria to 2. Hosting moves to a separate view. The boundary gains its kind and `HB-EXT-003` moves outside into a dashed external container. Dashed and dotted are separated and named in the legend. The rejected box gains the exception border and a label beginning `Rejected`. Owner and state are added.

Two criteria stay put, and saying so is the point. Placed text size stays at 1, because the content still does not fit at 12 point; the ledger records the number and names the choice to split or accept, which belongs to the author. Relationship labels reach 2 only after the last four connectors are labelled, which took longer than everything else, because two of them turned out to represent relationships nobody could name. The figure scores 22 with no zero and publishes, with the residual recorded rather than hidden.

## Quick-reference summary

![Four ordered quality gates, with each marked as needing human judgement or open to automation](../../diagrams/exported/svg/FIG-59-01-diagram-quality-gate.svg)

Figure FIG-59-01. What a figure must survive before it is published. The gates run in order because a beautifully legible figure that answers no question still fails, and the right-hand column says which gates you can hand to a script.

The ordering matters for cost. Gate 1 failures need the figure rethought; Gate 3 failures usually need only a redraw at a larger size or a shorter label.

| Rule | Check | Threshold |
|---|---|---|
| One purpose per diagram | Reverse read; deletion test | Reviewer's question matches the specification |
| Consistent abstraction | Elements tagged by level | One level plus marked context |
| Clear boundaries | Unlabelled containers, unenclosed elements, unlabelled crossings | All three counts zero |
| Relationship labels | Label coverage; one meaning per pattern | 100 per cent coverage |
| Legends and notation | Two-way encoding comparison; semantic validation | Both differences empty |
| Colour and accessibility | Measured contrast; greyscale read-back; placed size | 4.5:1 text, 3:1 graphics, declared point size |
| Naming | Identifier set difference | 100 per cent validated |
| Versioning | Register cross-check; regenerate and compare | Exact match both ways |
| Reviewability | Ledger row per figure with values | No blank measured column |

To build the equivalent for your own repository, write the thresholds down first, then automate every check that reads geometry or arithmetic out of the exported file rather than the source.

## Key takeaways

- A quality rule without a threshold is a preference. Write the number down before the argument, not during it.
- A high contrast ratio does not make a palette accessible: contrast measures lightness, so two hues of equal lightness score near 1:1 and colour vision deficiency stays invisible to the measurement.
- Pale category fills sit within a few per cent of each other in lightness, which is how they pass a contrast audit and fail a photocopier.
- Measure the export, not the source: a correct source can still render with clipped text or a label sitting on another label.
- Placed text size is arithmetic, not taste: smallest text units, times the scale factor into the page area, times 72.
- Arrow direction, caption agreement and whether a figure answers its question cannot be measured, so record them as judgements with a named reviewer and let `Not assessed` be honest.
- Low scores on purpose, abstraction and boundary usually indicate one defect, and the repair is to split the figure rather than tidy it.
- Every measured check should be able to fail a build, because a check that only produces advice will produce nothing.

## Practical exercise

Score this Simple Online Store checkout view. One boundary labelled `Online Store` contains Web Application, API Application, Order Database and Notification Worker. Payment Provider System and Delivery Partner System are plain boxes outside with no marking, and Customer and Customer Support Agent are plain boxes at the top. Seven connectors exist, of which three are labelled `HTTP`, `async` and `writes`. A green fill marks anything working and a red fill the failed-payment path, with no legend. The title reads `Online Store Architecture`, and there is no identifier, date, owner or state.

Score it against the twelve criteria, write the smallest revision that reaches 20 with no zero, and state which criteria cannot be raised without splitting the figure.

Review criteria: a strong answer scores 0 for legend, colour redundancy and provenance, and 0 or 1 for stated question, boundary and relationship labels. It notices that `HTTP` names a protocol rather than an interaction, so coverage is two of seven. It notices that green against red is the pairing Okabe and Ito warn against, and repairs it with a word in the label and a border pattern rather than a different red. It replaces the title with a question, marks the two partner systems as external and draws the two people as actors outside the boundary. It also states that abstraction and placed text size cannot be scored from a description, and asks for the export rather than guessing a value.

## Review checklist

- [ ] Each figure states one question, one primary audience and one deliberate omission.
- [ ] Every element belongs to one declared level, and any second level is marked as context.
- [ ] One primary boundary is named and typed, and every crossing connector is labelled.
- [ ] Connector label coverage is 100 per cent, and no line pattern carries two meanings.
- [ ] Every encoding appears in the legend and every legend entry in the figure, named in words.
- [ ] Lowest text contrast is at least 4.5:1, or 3:1 at 18 point and above, and every essential border, arrowhead and marker reaches 3:1.
- [ ] Every semantic role carries a non-colour cue, confirmed by a greyscale read-back.
- [ ] Smallest placed text size is calculated for the page target and recorded as a number.
- [ ] Every identifier validates against the governing catalogue, with one name form each.
- [ ] Identifier, version, date, owner and state agree with the register, and exports regenerate identically from source.
- [ ] The ledger separates measured from judged checks and gives a reason for every `Not assessed`.

## References and further reading

- [W3C-WCAG-2.2] World Wide Web Consortium, *Web Content Accessibility Guidelines (WCAG) 2.2*, W3C Recommendation, 5 October 2023, updated 12 December 2024. Supports every contrast ratio quoted here, the large-scale text definition and the colour-redundancy requirement; normative for web content, adopted for figures as an author decision.
- [NEI-COLOUR-VISION-2025] National Eye Institute, *Color Blindness*, last updated 5 November 2025. Supports the figure of about 1 in 12 men and the naming of the red-green, blue-yellow and complete forms; informative.
- [OKABE-ITO-CUD-2008] Masataka Okabe and Kei Ito, *Color Universal Design (CUD)*, 20 November 2002, modified 2008. Supports the population-specific red-green figures, the redundancy advice and the caution against red-green pairings; informative.
- [ISO-42010] ISO/IEC/IEEE 42010:2022, *Software, systems and enterprise, Architecture description*. Supports the view and viewpoint vocabulary behind the one-purpose and abstraction rules; normative for architecture-description terminology.
- [OMG-UML] Object Management Group, *Unified Modeling Language*, version 2.5.1. Supports the claim that conformance is a semantic property a validating tool can check and a drawing tool cannot; normative for UML validity.
- [OMG-BPMN] Object Management Group, *Business Process Model and Notation*, version 2.0.2. Supports the same conformance point for process figures; normative for BPMN validity.
- [OPEN-GROUP-ARCHIMATE-4] The Open Group, *ArchiMate 4 Specification*, 2026. Supports the requirement that a figure claiming ArchiMate notation be valid in it; normative for ArchiMate validity.
- [C4-OFFICIAL] C4 model official documentation. Supports the level-consistency rule and the point that C4 leaves the visual notation open, so a C4 figure needs its own legend; informative.
- [STRUCTURIZR-C4] Structurizr documentation. Supports generating exports from a version-controlled model rather than editing artefacts by hand; informative.
