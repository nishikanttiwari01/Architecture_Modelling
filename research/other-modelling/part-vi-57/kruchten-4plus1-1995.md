# Source Note: KRUCHTEN-4PLUS1-1995

## Bibliographic details

- Organisation or author: Philippe Kruchten, Rational Software Corporation
- Title: Architectural Blueprints, The "4+1" View Model of Software Architecture
- Version: Original article; author-posted copy on arXiv is labelled by the author as an early draft of better quality than the IEEE published version
- Publication date: November 1995
- Access date: 2026-08-06
- URL or identifier: IEEE Software, volume 12, issue 6, November 1995, pages 42 to 50; DOI 10.1109/52.469759; author-posted copy at arXiv:2006.04975
- Source type: Academic

## Supported claims

- Claim: A single architecture diagram usually cannot carry every concern, because its boxes end up meaning running programs, chunks of source code, physical computers and logical groupings at the same time, and its arrows end up meaning compilation dependencies, control flows and data flows at the same time.
- Intended chapter(s): Chapter 57
- Normative or interpretive: Interpretive. The paper is an influential practitioner and research article, not a standard. It is used to support the argument for question-first selection and for separating views.

- Claim: The 4+1 model organises the description of a software architecture as a logical view, a process view, a physical view and a development view, illustrated by selected use cases or scenarios that form a fifth view.
- Intended chapter(s): Chapter 57
- Normative or interpretive: Interpretive for the book's method; accurate reporting of the paper's own model.

- Claim: Multiple concurrent views allow the concerns of different stakeholders to be addressed separately, and functional and non-functional requirements to be handled separately.
- Intended chapter(s): Chapter 57
- Normative or interpretive: Interpretive.

## Relevant summary

The paper argues that architecture descriptions should be organised as several concurrent views, each addressing one specific set of concerns, rather than as one overloaded blueprint. It names four main views. The logical view is the object model of the design. The process view captures concurrency and synchronisation. The physical view describes the mapping of software onto hardware and its distributed aspect. The development view describes the static organisation of the software in its development environment. Selected use cases or scenarios form a fifth view that illustrates and connects the other four; the paper states that the architecture is in fact partly evolved from those scenarios.

The article's opening argument is the part most useful to Chapter 57: authors of single-diagram architecture pictures are described as struggling to represent more on one blueprint than it can actually express, so that readers cannot tell whether a box is a running program, a chunk of source code, a physical computer or a logical grouping of functionality.

For this handbook, the paper is used only for the multiple-view principle and the single-blueprint failure mode. Chapter 57 does not adopt the 4+1 view names as its own taxonomy, because the book teaches C4, BPMN, ArchiMate, DMN and data-modelling views instead.

## Terminology and version notes

The paper predates UML and ISO/IEC/IEEE 42010. Its notation suggestions are of their period and should not be presented as current practice. Where Chapter 57 needs formal vocabulary for stakeholders, concerns, views and viewpoints, it cites `[ISO-42010]`, not this paper. Use the source key `[KRUCHTEN-4PLUS1-1995]`.

The verification for this note used the author-posted PDF, whose first page prints "Paper published in IEEE Software 12 (6) November 1995, pp. 42-50".

## Copyright or reuse notes

Do not reproduce the paper's figures or extended passages. Paraphrase the argument and quote at most a short phrase with attribution. Chapter 57 paraphrases and does not quote.

## Verification status

Checked. Text of the author-posted copy read directly on 2026-08-06; title, author, venue, page range and the naming of the five views confirmed from the document itself.
</content>
