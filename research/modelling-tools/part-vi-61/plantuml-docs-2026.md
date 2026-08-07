# Source Note: PLANTUML-DOCS-2026

## Bibliographic details

- Organisation or author: PlantUML project
- Title: PlantUML official documentation (home, licence, getting started, FAQ, Smetana pages)
- Version: Current public documentation
- Publication date: Not stated
- Access date: 2026-08-06
- URL or identifier: https://plantuml.com/, https://plantuml.com/license, https://plantuml.com/starting, https://plantuml.com/faq, https://plantuml.com/smetana02
- Source type: Official guidance

## Supported claims

- Claim: PlantUML supports nine UML diagram types (sequence, use case, class, object, activity, component, deployment, state, timing) plus non-UML outputs including JSON, YAML, EBNF, regex, network, wireframe, ArchiMate-style, Gantt, mind map, work breakdown structure and entity relationship diagrams.
- Claim: PlantUML is free software under the GNU General Public License version 3 or later, and the licence terms state that generated images are not covered by the GPL.
- Claim: Export formats include PNG, SVG, LaTeX, EPS and ASCII art.
- Claim: The minimum recommended Java version is Java 11, with a separate build available for Java 8.
- Claim: Graphviz must be installed separately on Linux, while a compiled Graphviz is embedded in the Windows distribution.
- Claim: `!pragma layout smetana` selects Smetana, a Java port of Graphviz layout code, removing the need to launch an external dot program; the documentation names use case, class, object, component, deployment, state and legacy activity diagrams as the applicable types.
- Claim: Available layout engines include Graphviz (default, external program), Smetana, VizJs and ELK.
- Intended chapter(s): 61
- Normative or interpretive: Informative product documentation; authoritative for the tool's own licence and dependency statements.

## Relevant summary

PlantUML is text-to-diagram software. Its documentation lists a broad diagram-type catalogue that extends well beyond UML, states a GPL v3-or-later licence with an explicit carve-out for generated images, and documents its rendering dependencies: a Java runtime and a layout engine. Graphviz is the default layout engine and is an external program; the Windows distribution embeds a compiled copy, Linux users install it separately, and the Smetana pragma provides an in-Java alternative for the diagram types that need automatic node placement.

## Terminology and version notes

No product version number is asserted in the chapter for PlantUML itself, because the site does not present a single stable version banner on these pages. Java and Graphviz requirements are stated as documented on the access date.

## Copyright or reuse notes

Paraphrased. The single short quotation of the GPL statement is attributed. Generated images are explicitly outside the GPL per the licence page, which matters for figures produced for the book.

## Verification status

Checked
