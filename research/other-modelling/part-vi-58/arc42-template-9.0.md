# Source Note: ARC42-TEMPLATE-9.0

## Bibliographic details

- Organisation or author: arc42 (Gernot Starke, Peter Hruschka and the arc42 community)
- Title: arc42 architecture documentation template
- Version: 9.0
- Publication date: July 2025
- Access date: 2026-08-06
- URL or identifier: https://arc42.org/ , https://arc42.org/overview , https://arc42.org/download , https://docs.arc42.org/section-5/
- Source type: Official guidance (open, freely licensed documentation template)

## Licence or access conditions

The arc42 site states that the template is licensed under Creative Commons Attribution-ShareAlike 4.0 (CC BY-SA 4.0) and is free for personal and commercial use with attribution. Templates are published in AsciiDoc, Markdown, Word, HTML, LaTeX, reStructuredText, Textile and several tool-specific formats, each in a "plain" variant and a "with help" variant that embeds the official explanations.

## Supported claims

- Claim: arc42 is an open architecture documentation template, in version 9.0 as of July 2025, organised into twelve sections: Introduction and Goals; Constraints; Context and Scope; Solution Strategy; Building Block View; Runtime View; Deployment View; Crosscutting Concepts; Architectural Decisions; Quality Requirements; Risks and Technical Debt; Glossary.
  - Intended chapter(s): 58
  - Normative or interpretive: Normative for the template structure, version and licence.

- Claim: arc42's building-block guidance advises architects to prefer relevance over completeness, to specify important, surprising, risky, complex or volatile building blocks, and to leave out normal, simple, boring or standardised parts of the system.
  - Intended chapter(s): 58
  - Normative or interpretive: Normative as published arc42 guidance; Chapter 58 uses it as supporting authority for the idea that a minimum set is defined by relevance, not coverage.

- Claim: arc42 decomposes the building block view into levels, where level 1 is a whitebox of the overall system containing blackbox descriptions, and lower levels zoom into selected building blocks only as needed.
  - Intended chapter(s): 58
  - Normative or interpretive: Normative for arc42's own level scheme; Chapter 58 does not adopt arc42 levels as its notation, only the selective-detail principle.

## Relevant summary

arc42 answers the question of what to document and how, using a fixed skeleton of twelve sections that teams fill with their own decisions. The template has been in practical use since 2005. Its explicit position on detail is directly useful to Chapter 58: relevance is preferred over completeness, and standardised or unsurprising parts of a system should be omitted rather than drawn. This supports the chapter's central argument that deliberate exclusion is part of an architecture deliverable.

arc42 is a documentation structure rather than a notation. It does not prescribe UML, C4, BPMN or ArchiMate, and it does not define a minimum diagram set for any project context. Chapter 58's eight context-specific sets are author recommendations and are not attributed to arc42.

## Terminology and version notes

Use the source key `[ARC42-TEMPLATE-9.0]`. Record version 9.0 and July 2025 when the section structure or wording is cited, because arc42 revises its template periodically. Do not describe arc42 as a standard; it is an openly licensed template.

## Copyright or reuse notes

CC BY-SA 4.0 permits reuse with attribution and share-alike. Chapter 58 paraphrases the relevance guidance in a single sentence and does not reproduce template text, section help text or diagrams. If any arc42 wording is quoted verbatim in a later revision, attribution and the CC BY-SA 4.0 licence must be stated at the point of use.

## Verification status

Checked on 2026-08-06 against arc42.org (overview, download) and docs.arc42.org section 5.
