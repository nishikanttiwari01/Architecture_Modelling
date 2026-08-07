# Source Note: MADR-4.0.0

## Bibliographic details

- Organisation or author: ADR GitHub organisation, Markdown Any Decision Records project
- Title: MADR, Markdown Any Decision Records decision-record template
- Version: 4.0.0
- Publication date: 2024-09-17
- Access date: 2026-08-06
- URL or identifier: https://adr.github.io/madr/ and the template at https://github.com/adr/madr/blob/main/template/adr-template.md
- Source type: Official guidance from the maintaining project; community practitioner source, not a standard

## Supported claims

- Claim: Widely used modern decision-record templates add fields that Michael Nygard's 2011 article does not specify, including decision drivers, considered options, pros and cons of the options, confirmation and named decision participants.
- Intended chapter(s): Chapter 63.
- Normative or interpretive: Primary source for the MADR template itself; informative when used to characterise later ADR practice in general.

- Claim: A decision record may carry optional metadata separate from its narrative sections, such as status, date, decision-makers, consulted and informed.
- Intended chapter(s): Chapter 63.
- Normative or interpretive: Primary source for MADR; the practice of separating metadata from narrative is author interpretation.

## Relevant summary

MADR is a Markdown decision-record template maintained under the ADR GitHub organisation. Version 4.0.0 was released on 2024-09-17. The full template carries optional front-matter keys for `status`, `date`, `decision-makers`, `consulted` and `informed`, followed by the sections `Context and Problem Statement`, `Decision Drivers`, `Considered Options`, `Decision Outcome`, `Consequences`, `Confirmation`, `Pros and Cons of the Options` and `More Information`. Shorter `bare` and `minimal` variants of the same template are published alongside the full one.

The comparison that matters for Chapter 63 is that none of `Decision Drivers`, `Considered Options`, `Pros and Cons of the Options`, `Confirmation`, `date` or `decision-makers` appears in Nygard's original 2011 pattern, which specifies Title, Context, Decision, Status and Consequences. MADR is therefore useful evidence that these fields are later extensions, and it should not be used to describe what the original pattern requires.

The `adr.github.io` site describes an architectural decision record as a record that captures a single architectural decision and its rationale, and credits Nygard's 2011 post with popularising the concept.

## Terminology and version notes

Use source key `[MADR-4.0.0]`. Record the version, because MADR field names changed between major versions; MADR 3 and MADR 4 do not use identical section names. Do not describe MADR as a standard. It is a community template maintained in a public repository.

## Copyright or reuse notes

Do not reproduce the template file verbatim. Field names are quoted individually and attributed, which is sufficient for the comparison made in Chapter 63.

## Verification status

Checked
