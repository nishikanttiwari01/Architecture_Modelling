# Source Note: DRAWIO-DOCS-2026

## Bibliographic details

- Organisation or author: draw.io (diagrams.net)
- Title: diagrams.net product site and configuration documentation
- Version: Current public documentation
- Publication date: Not stated
- Access date: 2026-08-06
- URL or identifier: https://www.drawio.com/, https://www.drawio.com/doc/faq/configure-diagram-editor, https://www.drawio.com/blog/embedding-walkthrough
- Source type: Official guidance

## Supported claims

- Claim: draw.io is open source under the Apache 2.0 licence, as stated on the product site.
- Claim: Deployment options include the browser application at app.diagrams.net, a desktop application, a Visual Studio Code editor extension, and integrations for Confluence, Jira, Google, Microsoft, GitHub and Notion.
- Claim: Diagram content is stored as XML, and the editor configuration exposes a `compressXml` option whose default is `false`.
- Claim: Files can be saved with `.drawio`, `.drawio.svg` and `.drawio.png` extensions, and the image variants carry the editable diagram data embedded inside the image file.
- Claim: Exports include SVG, PNG and PDF.
- Intended chapter(s): 61
- Normative or interpretive: Informative product documentation.

## Relevant summary

draw.io is a general diagramming canvas rather than a modelling tool. It stores geometry and styles in XML, which can be diffed, but the XML can also be compressed or embedded inside an exported image, in which case the stored artefact is effectively opaque to code review. The chapter uses the documented `compressXml` default of `false` to make a practical recommendation: keep the XML uncompressed if you want reviewable diffs.

## Terminology and version notes

No product version is asserted. The chapter's statement that a general drawing tool enforces no metamodel is an interpretation supported by the absence of any validation feature in the documentation and by the official C4 tooling guidance on drawing versus modelling.

## Copyright or reuse notes

Paraphrased; short quotations of the licence and configuration option only.

## Verification status

Checked
