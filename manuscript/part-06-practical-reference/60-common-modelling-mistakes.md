---
title: "Common Modelling Mistakes"
chapter: 60
part: "part-06-practical-reference"
status: "Ready for Author Approval"
author: "Nishikant Tiwari"
last_updated: "2026-08-06"
---

# 60. Common Modelling Mistakes

## Chapter purpose

Turn vague discomfort with a diagram into a named defect, a stated harm and the smallest change that removes it.

Each mistake follows one shape: what it looks like on the page, the honest reason competent people produce it, the decision it damages, the smallest fix, a check a reviewer can run in under a minute, and the case where the apparently wrong thing is right. That last item matters, because a rule with no stated exception is dogma, and practitioners discard dogma the first time reality contradicts it.

## Reader outcomes

By the end of this chapter, you should be able to:

- name nine recurring defects precisely enough to raise them without sounding subjective;
- express each defect as a decision that becomes wrong, not as an appearance problem;
- apply a one-minute detection test to a diagram you have never seen;
- state the smallest correction, so a review produces an edit rather than a redraw; and
- recognise when each defect is acceptable, and triage a diagram into a defect register.

## Prerequisites and dependencies

Chapter 57, *How to Choose the Right Diagram*, and Chapter 58, *Minimum Diagram Sets*, cover which diagram to draw at all. Chapter 59, *Diagram Quality Guidelines*, sets the positive standard for one diagram; this chapter is its diagnostic companion. Chapter 61, *Modelling Tools and Diagrams as Code*, treats the last defect here, Chapter 62, *Architecture Review Checklists*, embeds these checks in governed review, and Chapter 63, *Building and Maintaining an Architecture Repository*, addresses the ownership problem behind stale diagrams.

## Required models and artefacts

This reference chapter produces no new diagram. It uses four author instruments: a defect description per mistake, a fast triage table, a defect register, and a review checklist.

## Worked examples

The worked review uses a Horizon Bank retail payment view drawn from the bank's application and interface catalogues. The exercise uses the Simple Online Store. Both are deliberately flawed, because a corrected diagram teaches the standard but not the diagnosis.

## Source requirements

Claims about what a notation requires come from primary sources: the Object Management Group for UML and BPMN, official C4 documentation, The Open Group for ArchiMate, the World Wide Web Consortium for accessibility, and ISO/IEC/IEEE 42010 for architecture-description vocabulary. The detection tests, triage table and severity judgements are author guidance.

## Everything-on-one-page

**On the page.** One frame carries actors, process steps, applications, databases and an infrastructure boundary, with the font shrunk to fit and a noun title such as "Payments".

**Why competent people do it.** It is often the only artefact anyone will read, so refusing an addition costs more than accepting it, and nobody owns the deletions.

**The decision it damages.** The diagram stops being falsifiable. A Horizon Bank view holding Retail Mobile Banking (HB-APP-002), Payment Orchestration (HB-APP-034), Name and Sanctions Screening (HB-APP-018) and Deposit Account Processing (HB-APP-020), plus a process strip, cannot say whether screening happens before funds are reserved. It asserts structure and order at once and neither precisely, so two teams implement opposite orders and the control behaves differently by channel.

**Smallest fix.** Put the question in the title, delete what does not answer it, and move the remainder to a second diagram.

**One-minute check.** Ask for the diagram's purpose in one sentence. If it needs "and", you have two diagrams.

**Acceptable when.** An orientation wall chart labelled as an index, never used for a decision, is legitimate, as is a C4 system landscape diagram [C4-OFFICIAL]. The defect is breadth plus a claim of decision support.

## Unlabelled arrows

**On the page.** Boxes joined by plain lines, with nothing to say what flows or who initiates. A label reading "uses" is the same defect wearing a coat.

**Why competent people do it.** Labels are the first casualty of layout, and an unlabelled line can be a way of not lying when nobody has agreed whether the exchange is a call or a nightly file.

**The decision it damages.** C4 guidance is explicit that every line should be labelled consistently with the direction and intent of the relationship, and warns against labels such as "Uses" [C4-OFFICIAL]. Two Horizon Bank exchanges could produce the same line from Payment Orchestration (HB-APP-034) to Name and Sanctions Screening (HB-APP-018): HB-INT-026, an API that screens before release, and HB-INT-059, an event that publishes an alert. The first makes a screening outage a payment outage; the second does not, so the availability target is set from a guess.

**Smallest fix.** Verb, object, direction: "requests sanctions decision before release". Add the technology on container-level views.

**One-minute check.** Cover the boxes and read only the lines. If you cannot tell who initiates and what is exchanged, the labels are absent.

**Acceptable when.** Some notations carry meaning structurally. In BPMN a sequence flow shows order inside one pool and does not cross a pool boundary, while a message flow connects two separate pools and must not join objects inside the same pool [OMG-BPMN]. UML sequence diagrams distinguish synchronous, asynchronous and reply messages by line and arrowhead style [OMG-UML]. Whiteboard work is exempt.

## Mixed abstraction

**On the page.** Elements that cannot be peers sit side by side. An Online Store container view shows Web Application, API Application, Order Database and Notification Worker, and also a `PriceCalculator` class.

**Why competent people do it.** The detail is where the risk lives, so an author who has spent a fortnight inside one component wants it visible rather than one click away.

**The decision it damages.** C4 defines a hierarchy of software system, container, component and code so that different stories reach different audiences [C4-OFFICIAL]. A reader sizing deployment, ownership or an on-call rota now counts five deployable things where there are four. The class also acquires false importance, because its peers are absent.

**Smallest fix.** Put the level in the title, then promote the odd element or move it to a component view of its container.

**One-minute check.** Pick two elements and ask whether one could contain the other. If yes and they are drawn as peers, the levels are mixed.

**Acceptable when.** Bridging views are useful, and a C4 deployment diagram intentionally shows containers within infrastructure. A C4 container is a separately runnable or deployable unit or data store, a term chosen not to imply anything about physical execution [C4-OFFICIAL], so a container view does not describe hosting. State the mix deliberately.

## Decorative colour

**On the page.** Six or eight fill colours and no key, often from the tool's default theme, so shape type rather than architectural meaning drives the colour.

**Why competent people do it.** Colour is the cheapest way to make a dense picture feel organised, and many tools apply it automatically, so no decision was ever taken.

**The decision it damages.** WCAG 2.2 Success Criterion 1.4.1, Use of Color, at Level A, requires that colour is not the only visual means of conveying information or distinguishing an element [W3C-WCAG-2.2]. Horizon Bank's landscape carries the lifecycle markers Target, Mixed, Legacy retained initially and Transitional. Carried by fill alone, a pack printed in greyscale loses the distinction between the Core Deposit System and the Payments Platform, so an investment decision rests on a signal the reader cannot see.

**Smallest fix.** Remove the colour, or add a key plus a redundant cue such as a text tag, border style or icon.

**One-minute check.** View it in greyscale, or ask what one shape's colour means. "That is just how the tool draws it" is the finding.

**Acceptable when.** Colour applied uniformly as house style, carrying no information, is honest, and colour that reinforces a label is an improvement. The defect is colour as the sole carrier of meaning.

## Missing responsibilities

**On the page.** Boxes named after products, vendors or teams. Nothing says what the thing is responsible for.

**Why competent people do it.** Product names are the words people use in stand-ups, and writing a responsibility forces a boundary argument the author may have been postponing.

**The decision it damages.** C4 guidance asks that every element carries an explicit type and a short description giving an at-a-glance view of key responsibilities [C4-OFFICIAL]. Horizon Bank's catalogue draws a boundary vendor names hide: the Customer Onboarding Orchestrator (HB-APP-016) coordinates capture, verification, due diligence, decision and fulfilment, while Know Your Customer Case Management (HB-APP-017) manages assessments, periodic reviews, evidence and exceptions. As two vendor boxes, it is unclear which holds the periodic review date. Both teams build a scheduler, or neither does, and a review falls due with no owner.

**Smallest fix.** One line under each name in the form verb plus object, plus the element type.

**One-minute check.** Cover the names and read only the descriptions. If you cannot tell the boxes apart, the responsibilities are missing.

**Acceptable when.** External systems whose internals are not your concern need none, so an Online Store context diagram can carry Payment Provider System and Delivery Partner System undecomposed. State what your system expects from them, because that expectation is the part that can be wrong.

## Missing protocols

**On the page.** Labels that describe intent correctly but say nothing about interaction style, contract or failure behaviour: "sends payment", "gets customer details", "publishes updates".

**Why competent people do it.** Architects are rightly trained to avoid premature technology commitment, and adding a transport to a logical view can assert a choice the viewpoint excluded.

**The decision it damages.** Interaction style determines who owns retries, ordering and duplicate suppression, and what the customer sees when the far side is down. C4 guidance asks that container-level relationships carry an explicit technology or protocol label [C4-OFFICIAL]. The detail belongs in a referenced contract, whether an HTTP description [OPENAPI-3.1.1] or a message-driven one [ASYNCAPI-3.1.0], and the availability expectation belongs in a six-part quality attribute scenario [SEI-QAS-2013], not in an adjective.

| Relationship as drawn | Catalogue entry | What the label must add | Decision it changes |
|---|---|---|---|
| Mobile banking to Payment Initiation Service | HB-INT-023, API | Synchronous, contract reference, timeout behaviour | Whether the customer sees a failure or a pending payment |
| Orchestration to Name and Sanctions Screening | HB-INT-026, API | Synchronous, blocking before release | Whether screening downtime stops payments |
| Orchestration to Deposit Account Processing | HB-INT-027, API | Synchronous funds control, reservation semantics | Where the atomicity boundary sits |
| Party Master to event consumers | HB-INT-021, Event | Asynchronous, ordering and replay expectation | Whether consumers must be idempotent |

**Smallest fix.** Add interaction style, contract reference and one word about failure. "Synchronous, HB-INT-026, blocks release" is enough.

**One-minute check.** Point at a line and ask what the caller does when it fails. If nobody can answer from the diagram, the protocol is missing.

**Acceptable when.** A view whose stated viewpoint excludes technology should exclude it. Horizon Bank's interface catalogue records logical exchanges and states that transport, protocol, version and service-level are separate concerns. The defect is silence, not abstraction.

## No source of truth

**On the page.** Two or three systems each drawn holding the same information, often labelled `Customer` or `Order`, with arrows both ways and nothing stating which side wins.

**Why competent people do it.** Several systems genuinely hold copies, and naming one authoritative is an organisational act rather than a drawing act. Drawing all three is accurate; omitting authority causes the harm.

**The decision it damages.** Data management practice separates ownership and stewardship from physical custody [DAMA-DMBOK2-2017]. Horizon Bank qualifies authority rather than avoiding it: HB-SOR-01 is authoritative for verified party identity after approved identity resolution for the relevant legal entity and effective time, and the catalogue adds that authoritative does not mean sole copy. Draw Party Master and Customer Information (HB-APP-015), Customer Relationship Management (HB-APP-012) and the Enterprise Analytical Data Platform (HB-APP-081) each with a customer store and no authority marking, and a remediation team will correct addresses in the analytical platform. The next extract overwrites them and the defect returns next quarter.

**Smallest fix.** Mark one element as authority for a named information item and mark other holders derived. In the Online Store that is one edit: the Order Database is authoritative for Order, so a status copy in the Notification Worker is derived.

**One-minute check.** Point at a data name and ask which system is right if two disagree at three in the morning. Hesitation is the finding.

**Acceptable when.** Authority is genuinely split by attribute, lifecycle stage, legal entity or effective time. Record the qualification, as Horizon Bank does under HB-SOR-08, where initiation is authoritative before acceptance and orchestration for execution status.

## Stale diagrams

**On the page.** No date, version or owner, or a date two years old. The reliable tell is a name nobody uses any more, or a decommissioned system drawn as current.

**Why competent people do it.** Diagrams are updated when someone needs them and nobody is funded to maintain them between times. A copy in a slide deck cannot be updated centrally, so copies outgrow the source.

**The decision it damages.** An architecture description is a work product with identified stakeholders and concerns [ISO-42010], and one whose currency is unstated cannot be assessed against them. A stale diagram is worse than none, because it is trusted. If a Horizon Bank landscape still shows the Enterprise Integration Platform carrying an exchange that has moved to the Enterprise Event Streaming Platform (HB-APP-076), an outage impact assessment under-counts affected journeys in one place and over-counts them in another, and the resilience exercise is designed for last year's estate.

**Smallest fix.** Give every published diagram a title, owner, date and status. The more useful fix is subtraction: a diagram no decision depends on should be deleted. Where the picture cannot carry reasoning, use a decision record [NYGARD-ADR-2011].

**One-minute check.** Find the date and the owner within ten seconds. If either is absent, treat every claim as unverified and say so.

**Acceptable when.** A frozen, explicitly dated baseline is meant to stop changing, and Chapter 30, *Change and Migration*, depends on that. A diagram labelled "as at" a date is evidence; an undated diagram is a rumour.

## Tool-driven modelling

**On the page.** A generated dependency graph of every service in the estate, a repository entry where every metamodel field is populated because the field exists, or a view that uses many element types correctly and answers no question.

**Why competent people do it.** Generation is cheap and feels defensible, because output derived from configuration is at least true, and completeness reads as rigour to a governance forum.

**The decision it damages.** An accurate view that does not select is useless. The value of diagrams as code comes from defining a model once and curating narrow views from it [C4-OFFICIAL, STRUCTURIZR-C4]. Horizon Bank's interface catalogue holds over a hundred logical exchanges; rendering all of them hides the fact a capacity decision needs, that Payment Orchestration (HB-APP-034) calls Name and Sanctions Screening (HB-APP-018) and Deposit Account Processing (HB-APP-020) synchronously inside the customer's wait. Notation choice fails the same way: ArchiMate 4 offers a broad concept set [OPEN-GROUP-ARCHIMATE-4], and using more of it than the concern requires reduces readability without adding correctness.

**Smallest fix.** Keep the generated model and hand-pick the view. Define one named view per question with an explicit element filter.

**One-minute check.** Ask what would have been on this diagram if the tool did not exist. "Fewer things, drawn differently" means the tool is driving.

**Acceptable when.** Generated inventory views suit completeness audits and change detection between releases, where the question is what exists or what changed. They are the wrong instrument for communication.

## Worked example

Horizon Bank circulates one A3 landscape titled "Payments" ahead of a resilience review. It shows a customer actor, the six applications on the retail payment path from Retail Mobile Banking (HB-APP-002) to Payment Routing and Clearing (HB-APP-035), the Enterprise Event Streaming Platform, a strip of six process steps along the bottom, and a box labelled with a cloud region. Every connector is a plain arrow, four fill colours are used with no key, and there is no date or owner.

| Defect | Evidence on the page | Decision it damages | Minimal fix |
|---|---|---|---|
| Everything-on-one-page | Actors, applications, process steps and infrastructure in one frame | Reviewers cannot agree what the view asserts, so no finding closes | Retitle as a question; move the strip out |
| Mixed abstraction | Process steps and a region drawn as peers of applications | Deployment counts read from a view describing neither | Move the region to a deployment view |
| Unlabelled arrows | Orchestration to screening and to deposits are plain arrows | Availability target set without knowing whether screening blocks release | Label HB-INT-026 and HB-INT-027 with intent |
| Missing protocols | No interaction style anywhere on the view | Retry, timeout and idempotency ownership unassigned | Add style, contract reference and a failure word |
| Decorative colour | Four fills, no key; lifecycle marker carried by colour alone | Greyscale readers cannot separate target platforms from legacy | Add a key and a text tag on each element |
| No source of truth | Initiation and orchestration both shown holding payment status | Operations cannot say which status is correct in an incident | Mark the HB-SOR-08 split by lifecycle stage |
| Stale diagram | No date, owner or version | Every other finding is unverifiable, because currency is unknown | Add a title block with owner, date and status |

The corrected package is three narrow diagrams: a container-level view titled "Which synchronous dependencies sit inside a retail payment's customer wait?", with HB-INT-023, HB-INT-026 and HB-INT-027 labelled by style and intent; a sequence view that settles whether the screening decision precedes funds reservation; and an ownership view carrying lifecycle markers as text tags with a key. Six of the seven defects were fixed by editing rather than redrawing, and the review took ten minutes because the checks were run in sequence rather than by reading the diagram whole.

## Quick-reference summary

![Nine symptoms, the decision each one damages, and the smallest change that removes it](../../diagrams/exported/svg/FIG-60-01-mistake-triage-map.svg)

Figure FIG-60-01. From symptom on the page to the decision it damages. Each row moves left to right from what a reviewer can see, through the cost that makes it worth raising, to the least change that fixes it.

The closing band matters as much as the rows. Every symptom here is correct in some situation, so judge each against the decision the figure exists to support rather than against the row itself.

Read the symptom column first, because a symptom is what a reviewer actually notices.

| Symptom on the page | Likely mistake | One-minute check | Smallest fix |
|---|---|---|---|
| Font shrunk to fit; noun title | Everything-on-one-page | Ask for the diagram's question in one sentence | Split at the "and"; retitle each half |
| Plain lines, or labels reading "uses" | Unlabelled arrows | Cover the boxes; read only the lines | Verb, object and direction on every line |
| Nobody can say what happens on failure | Missing protocols | Ask what the caller does on timeout | Add style, contract reference, failure word |
| One box far more detailed than its neighbours | Mixed abstraction | Ask whether an element could contain a peer | Promote, demote or move it down a level |
| Many fills, no key | Decorative colour | View in greyscale; ask what one colour means | Add a key plus a text tag or border style |
| Boxes named after vendors or teams | Missing responsibilities | Cover the names; try to tell them apart | One verb-plus-object line and a type per box |
| Same data name in several boxes | No source of truth | Ask which is right if two disagree at 3 a.m. | Mark one authority; mark the rest derived |
| No date, owner or version | Stale diagram | Find the date and owner in ten seconds | Add a title block, or delete the diagram |
| Every metamodel field populated | Tool-driven modelling | Ask what would be here without the tool | Curate one named view per question |

## Key takeaways

- A defect is worth raising only if you can name the decision it damages. "It looks cluttered" is not a finding; "a reader cannot tell which system owns the customer record, so two teams both build it" is.
- These defects are usually produced by competent people responding to real pressure, and a diagnosis that assumes incompetence gets argued with rather than fixed.
- Every mistake here has a legitimate case: breadth suits a landscape view, a frozen dated baseline is evidence rather than staleness, and colour is fine when it reinforces a label instead of replacing one.
- The smallest fix is nearly always an edit, so a review should produce labels, keys, tags and title blocks rather than a request to start again.
- Deleting a diagram is a legitimate correction, because an unused diagram costs maintenance and creates risk when it goes stale.
- Notations differ in how much they carry structurally: BPMN answers some questions by construction, while a box-and-line drawing answers none without labels.
- Generated diagrams solve accuracy and create a selection problem, because the model can be generated but the view has to be chosen.

## Practical exercise

A colleague circulates one diagram for the Simple Online Store, titled "Online Store Architecture", ahead of a decision on whether order notifications can be moved to a third-party provider. List the defects and the minimal fix for each in a register with four columns: defect, evidence, decision damaged, minimal fix. Do not redraw it. Then answer one further question: which single fix most improves the notification-provider decision, and why?

The diagram shows a stick figure labelled Customer; boxes labelled Web Application, API Application, Order Database, Notification Worker, Payment Provider System and Delivery Partner System; a smaller box inside Notification Worker labelled `TemplateRenderer`; a box labelled Order Data drawn next to both Order Database and Notification Worker; four fill colours, with green used for the two external systems; plain arrows between every adjacent pair; and the words "Take payment" and "Fulfil order" as free text between boxes. There is no date, owner or key.

A strong answer identifies at least six defects: mixed abstraction, because `TemplateRenderer` is a code-level element in a container-level view; no source of truth, because Order Data sits beside two elements with no authority marking; unlabelled arrows, because no connector states intent, direction or style; missing protocols, because nothing says whether the Notification Worker reads the Order Database or consumes events; decorative colour, because green carries a meaning never stated; and a stale, unowned diagram, because there is no date, owner or version. It should also note that the two external systems legitimately have no internal responsibilities.

The suggested answer to the final question is the protocol and authority pair on the Notification Worker's connection to order information. If the worker reads the Order Database directly, moving notifications outside means exporting a database dependency and probably a data-residency question. If it consumes order events, the move is a subscription change. That one label decides whether the option is cheap or structural. An answer that ranks the colour key first has confused tidiness with consequence.

## Review checklist

- [ ] The title states a question or a decision, not a topic, and every element helps answer it.
- [ ] All elements sit at one abstraction level, or the caption justifies the mix.
- [ ] Every element has an explicit type and a short responsibility, except external systems out of scope.
- [ ] Every line states intent and direction; none reads only "uses" or "integrates with".
- [ ] Integration lines state interaction style, contract reference and failure behaviour, or the viewpoint excludes technology.
- [ ] Colour is either meaningless house style or accompanied by a key and a redundant cue.
- [ ] Each shared information item names one authority, with other holders marked derived or the split qualified.
- [ ] The diagram carries title, owner, date, version and status, or is an explicitly dated frozen baseline.
- [ ] Generated content has been curated into a view that answers one question.
- [ ] A reader who was not in the room can run the one-minute checks and reach the same findings.
- [ ] Every finding names the decision it damages and proposes the smallest fix.

## References and further reading

- [C4-OFFICIAL] C4 model, *The C4 model for visualising software architecture*, c4model.com, accessed 2026-08-06. Supports the abstraction hierarchy, the container definition, and the guidance on labelled lines, element types and descriptions, technology labels and keys; informative.
- [OMG-BPMN] Object Management Group, *Business Process Model and Notation*, version 2.0.2, January 2014. Supports the sequence-flow and message-flow constraints relative to pools; normative.
- [OMG-UML] Object Management Group, *Unified Modeling Language*, version 2.5.1, December 2017. Supports the distinct styles for synchronous, asynchronous and reply messages; normative.
- [W3C-WCAG-2.2] World Wide Web Consortium, *Web Content Accessibility Guidelines 2.2*, W3C Recommendation, 5 October 2023, updated 12 December 2024. Supports Success Criterion 1.4.1 Use of Color at Level A; normative, applied here by analogy to printed diagrams.
- [ISO-42010] ISO/IEC/IEEE 42010:2022, *Software, systems and enterprise, Architecture description*. Supports treating a diagram as part of a description with stakeholders and concerns; normative for vocabulary, interpretive for currency.
- [DAMA-DMBOK2-2017] DAMA International, *DAMA-DMBOK*, second edition, 2017. Supports separating data ownership and stewardship from physical custody; informative.
- [SEI-QAS-2013] Software Engineering Institute, *Eliciting and Specifying Quality Attribute Requirements*, 2013. Supports the six-part quality attribute scenario; informative.
- [OPENAPI-3.1.1] OpenAPI Initiative, *OpenAPI Specification*, version 3.1.1, 2024-10-24. Supports referencing an HTTP contract instead of drawing its detail; normative for the format.
- [ASYNCAPI-3.1.0] AsyncAPI Initiative, *AsyncAPI Specification*, version 3.1.0, 2026-01-31. Supports the same point for message-driven interfaces; normative for the format.
- [STRUCTURIZR-C4] Structurizr documentation, accessed 2026-08-06. Supports the position that one model yields several curated views; informative.
- [OPEN-GROUP-ARCHIMATE-4] The Open Group, *ArchiMate 4 Specification*, 27 April 2026. Supports the existence of a broad concept set, used only to argue that excess concepts reduce readability; normative for the language.
- [NYGARD-ADR-2011] Michael Nygard, *Documenting Architecture Decisions*, 2011-11-15. Supports recording rationale in a decision record rather than on a diagram; informative.
