---
title: "Modelling Tools and Diagrams as Code"
chapter: 61
part: "part-06-practical-reference"
status: "Ready for Author Approval"
author: "Nishikant Tiwari"
last_updated: "2026-08-06"
---

# 61. Modelling Tools and Diagrams as Code

## Chapter purpose

Help you choose modelling tools deliberately and assemble a toolchain that still works in two years. The chapter compares drawing tools, repository tools and text-based generators, then shows a pipeline in which the source of truth is text, the published image is generated, and an automated check fails the build when the two disagree.

## Reader outcomes

By the end of this chapter, you should be able to:

- say what each tool category does well, what it does badly, and what its output can be reused for;
- explain how a tool behaves under version control and in code review;
- write a small, correct diagram in PlantUML, Mermaid and the Structurizr Domain-Specific Language (DSL);
- distinguish a model that can be queried from a picture that must be redrawn;
- design a reproducible render, validate and publish pipeline with a gate that can fail; and
- recognise which tool facts are volatile and check them against the official source.

## Prerequisites and dependencies

Chapter 57 explains how to choose a diagram type and chapter 58 defines minimum diagram sets; this chapter assumes that choice is made. Chapter 59 sets the quality bar these checks partly enforce and chapter 60 lists the mistakes no tool prevents. Chapter 62 supplies review checklists and chapter 63 covers the wider architecture repository. Parts II and III teach the notations, so Unified Modeling Language (UML), Business Process Model and Notation (BPMN), ArchiMate, C4 and Decision Model and Notation (DMN) syntax is not repeated here.

## Required models and artefacts

This chapter produces no new figures. Its artefacts are comparison tables, three runnable listings and a described pipeline. If you adopt the approach, you will create a figure register, one source file per figure, a renderer invocation, a committed export and a job that re-renders and compares.

## Worked examples

The Simple Online Store gives first exposure: one small architecture in three text notations. Horizon Bank gives the realistic case: a governed payment figure moving through register, specification, source, render, validation and review.

## Source requirements

This is the most perishable chapter in the book. Versions, licences and product names change between drafting and reading. Every product claim below was checked against the vendor's or standards body's own page on 6 August 2026, and the access date is stated wherever a number appears. Treat those numbers as evidence that a check was performed, not as a promise about what you will download. Where a source does not state something, this chapter says so rather than filling the gap.

## General diagramming tools

A general diagramming tool lets you place shapes on a canvas and connect them. Draw.io, also published as diagrams.net, is the example used in this book. Its site states that it is open source under the Apache License 2.0 and available as a browser application, a desktop application, a Visual Studio Code extension and integrations for Confluence, Jira and several document platforms (checked 2026-08-06).

It solves layout you cannot get from an algorithm: capability maps, heat maps, roadmaps and posters need deliberate placement. It is bad at meaning. The file holds geometry and styles, not a metamodel, so nothing stops you drawing an ArchiMate component containing a BPMN task. There is no query, no validation and no reuse: to show the same application twice you copy it, and copies drift. The official C4 tooling guidance draws exactly this line between modelling structured data and drawing boxes and lines.

A `.drawio` file is XML and can diff, but nudging one shape rewrites coordinates and buries the semantic change. The configuration documentation records a `compressXml` setting defaulting to `false` (checked 2026-08-06). Compressed files, and the `.drawio.svg` and `.drawio.png` variants with editable XML embedded in the image, give reviewers an opaque blob. The output reuses well as a picture and badly as data.

## UML tools

UML tools fall into three groups: repository tools holding a real model, drawing tools with UML shape libraries, and text generators.

OMG lists UML 2.5.1, dated December 2017, as the current formal version, and publishes XML Metadata Interchange (XMI) documents for the abstract syntax metamodel, primitive types, the standard profile and the diagram interchange metamodel (checked 2026-08-06). XMI is why one repository tool can, in principle, hand a model to another. How faithfully a diagram survives that journey depends on each implementation, so test the round trip with your own models before depending on it.

Repository tools such as Sparx Systems Enterprise Architect store an element once, show it on many diagrams, support traceability queries, and offer team repositories with their own version-control integration. The costs are a licence, a learning curve, and a review workflow unlike code review: a proprietary repository produces no readable pull-request diff, so approval happens inside the tool. Editions and features change, so check the vendor's site rather than any book. Text generators such as PlantUML invert that trade: readable diffs, but each file is a diagram rather than a model, so a class on four diagrams is written four times.

## C4 tools

C4 is explicitly notation independent and tooling independent, so no tool is required and none forbidden. What it requires of the output is concrete: every diagram should have a title describing its type and scope and a key explaining the notation, and acronyms should be understandable or explained in that key. Containers and components should state their technology, and relationships should be labelled, naming a technology or protocol where communication crosses a process boundary (checked at c4model.com, 2026-08-06).

A container in C4 is an application or a data store that must be running for the system to work. The official documentation acknowledges that many developers now associate the word with Docker, and states that the C4 term was chosen as a generic descriptor without implying anything about how the thing executes. It may be a Docker container, a serverless function, a database schema or a batch job.

Structurizr holds a C4 model; C4-PlantUML instead gives PlantUML a set of C4 macros and produces individual diagrams. This repository pins that library locally at version 2.9.0, and a validator rejects any unversioned remote include, because a library that changes upstream silently changes published figures.

## BPMN tools

BPMN files are sometimes executed, so the gap between a drawing and a model becomes financially visible. OMG lists BPMN 2.0.2, adopted January 2014, as the current formal version, and publishes the interchange schemas `BPMN20.xsd`, `BPMNDI.xsd`, `DC.xsd`, `DI.xsd` and `Semantic.xsd` (checked 2026-08-06). The Diagram Interchange part matters: one `.bpmn` file holds both what the process means and where the shapes sit.

Camunda Desktop Modeler is the BPMN and DMN editor used in this book. Its documentation describes a desktop application for modelling BPMN, DMN and forms that supports building executable diagrams, and it registers file associations for `.bpmn`, `.dmn`, `.rpa` and `.form` (checked 2026-08-06). The download page listed version 5.49.0, released 14 July 2026, on the day it was checked. That number will be wrong soon; read it as a worked example of recording an access date.

A semantic modeller solves validity: it refuses constructs a shape library never notices. It is bad at portability of executable detail, because engine-specific properties travel as vendor extension elements, so a file can be valid BPMN and still be unusable by another engine. The OMG BPMN Model Interchange Working Group exists because interchange between conforming tools has been hard, and publishes per-tool test results worth reading before you assume portability.

## ArchiMate tools

ArchiMate tools also split into repository and drawing tools, and here the gap between specification and implementation is easy to observe. The Open Group published ArchiMate 4 on 27 April 2026, with 3.2 from October 2022 as the previous version. Archi, the widely used open-source ArchiMate toolkit, listed version 5.9.0 released 14 April 2026 and stated support for ArchiMate 3.2 (checked 2026-08-06). Tools follow specifications rather than leading them, so if your governance documents mandate a version, confirm your tool implements it before promising conformance.

Archi stores models in a `.archimate` file and supports collaboration through the coArchi plugin, which versions a model in a Git repository, allows offline work, and presents a conflict dialog when two people change the same concept. This is a useful middle path: a real model, versioned in Git, but reviewed inside the tool rather than as a readable diff.

For interchange, The Open Group publishes the ArchiMate Model Exchange File Format, with schemas for versions 3.1 and 3.2 covering model, view and diagram exchange, and maintains a register of certified ArchiMate tools (checked 2026-08-06). Consult that register rather than inferring certification from marketing material.

## Mermaid

Mermaid is a JavaScript diagramming tool that turns Markdown-inspired text definitions into diagrams rendered as Scalable Vector Graphics (SVG) in the browser, released under the MIT licence (checked 2026-08-06). Its documented list covers flowchart, sequence, class, state, entity relationship, Gantt, C4, mindmap and timeline diagrams among others.

Mermaid solves the diagram that belongs next to the prose. Many code hosts and documentation generators render fenced Mermaid blocks natively, so a small flow lives inside the file it explains, with no build step and no exported image to keep in step.

```mermaid
flowchart LR
    A[Customer places order] --> B{Payment authorised?}
    B -- Yes --> C[Reserve stock]
    B -- No --> D[Offer another payment method]
    C --> E[Confirm order]
```

It is bad at anything needing precision or formality: detailed UML, conformant BPMN, formal ArchiMate, and any diagram large enough that automatic layout produces crossings you cannot control. Its output is a picture, with no notion of an element appearing on two diagrams. Two platforms on different Mermaid versions can also draw the same source differently, so where you need a stable export, render it with the separate command-line project and commit the result.

## PlantUML

PlantUML is text-to-diagram software licensed under the GNU General Public License version 3 or later, with the explicit note that generated images are not covered by that licence (checked 2026-08-06). Its site lists nine UML diagram types, sequence, use case, class, object, activity, component, deployment, state and timing, plus non-UML outputs including entity relationship, ArchiMate-style, Gantt, mind map and network diagrams. It exports PNG, SVG, LaTeX, EPS and ASCII art.

The rendering dependency catches teams out. The getting-started documentation gives Java 11 as the minimum recommended version, with a separate build for Java 8, and states that Graphviz is installed separately on Linux while a compiled Graphviz is embedded in the Windows distribution (checked 2026-08-06). For layout-dependent types, `!pragma layout smetana` selects Smetana, a Java port of the Graphviz layout code, removing the external program. If your build agents are Linux containers, decide this before your first red build.

```plantuml
@startuml
title Online Store payment authorisation
actor Customer
participant "Web Application" as Web
participant "API Application" as Api
participant "Payment Provider System" as Payments

Customer -> Web: Confirm order
Web -> Api: Place order
Api -> Payments: Request authorisation
Payments --> Api: Authorisation result
Api --> Web: Order accepted
@enduml
```

PlantUML solves coverage from one text format: this book renders UML, C4, ArchiMate-style and explanatory figures through one toolchain with a shared style include. It is bad at layout control on anything crowded, and it has no model. There is no shared Online Store element, only files that each spell the name; rename three of them and nothing complains.

## Structurizr DSL

Structurizr is the original tool for the C4 model, written by the model's author. You write a model once and derive several views from it. The DSL wraps a `model` block and a `views` block inside a `workspace`, so one `softwareSystem` can appear in a context view, a container view and a dynamic view without being redefined.

```text
workspace "Online Store" "Teaching example" {

    model {
        customer = person "Customer"
        store = softwareSystem "Online Store"
        payments = softwareSystem "Payment Provider System"

        customer -> store "Places orders using"
        store -> payments "Requests authorisation from"
    }

    views {
        systemContext store {
            include *
            autoLayout lr
        }
    }

}
```

Renaming the store is one edit. Asking which systems it depends on is a property of the model rather than a reading of a picture. The command-line tool exports a workspace to PlantUML, C4-PlantUML, Mermaid, DOT, D2, WebSequenceDiagrams, Ilograph, Structurizr JSON, a theme or a static site (checked 2026-08-06), so the model can outlive the viewer.

Structurizr DSL is bad at everything that is not C4: no BPMN collaboration, no DMN table, no UML state machine. Layout is the other trade-off, since `autoLayout` is cheap and deterministic but rarely what you would have chosen. Product availability is the volatile part. Structurizr Lite is described as a free and open-source version for viewing and editing diagrams from a DSL or JSON workspace, run as a Docker image or a Spring Boot application, and its documentation warns that it is designed for one person and that concurrent access to a folder can corrupt the workspace. On the day this was checked, the home page linked to a cloud service end-of-life announcement and a successor named vNext. Read structurizr.com before committing to it.

## Version control

The question separating toolchains is not whether files sit in Git but whether a reviewer can see what changed. Everything here can be committed. Few produce a diff a human can read.

| Tool | Notations | Where the model lives | Diffability | Rendering dependency | Round trip and reuse | Best fit |
|---|---|---|---|---|---|---|
| PlantUML | UML, C4 macros, ArchiMate-style, ERD | Per file; a file is a diagram | High: line-oriented text | Java; Graphviz external on Linux | Export only; elements repeated per file | Broad notation coverage in Git |
| Mermaid | Flowchart, sequence, class, state, ERD, C4 | Per fenced block or `.mmd` file | High: short text beside the prose | JavaScript, native on many platforms | Export only; renderer version changes output | Small diagrams inside Markdown |
| Structurizr DSL | C4 only | One workspace: model plus views | High: a rename is one edit | Java tool or container | Queryable; exports to PlantUML, Mermaid, DOT | C4 across many views |
| Draw.io, graphical | Any, because it enforces none | Per file: geometry, no metamodel | Low: coordinates dominate | The editor only | A picture, not data | Hand-laid maps and roadmaps |
| Archi with coArchi, graphical | ArchiMate | Repository model versioned in Git | Low as text; plugin gives a conflict dialog | Desktop application | Real model; Open Exchange format | Governed models, several authors |
| Camunda Modeler, graphical | BPMN, DMN, forms | Per file: standard XML with layout | Medium: layout changes dominate | Desktop application | Standard interchange; extensions vendor-specific | Processes to validate or execute |

Three practices make any of these reviewable. Keep one figure per file with a stable identifier in the filename. Pin everything affecting appearance: tool version, macro library, style include and fonts. Review source and picture together, by requiring the regenerated export in the same commit.

## Generation and publishing

![Five pipeline stages from text source to committed export, each paired with the failure that appears without it](../../diagrams/exported/svg/FIG-61-01-diagrams-as-code-pipeline.svg)

Figure FIG-61-01. A diagrams-as-code pipeline, and what fails without each stage. The row beneath the pipeline is the argument for building each stage: it names the observable state of a team that skipped it.

The lower band is the choice you make once and then live with. None of the three families is better than the others, and the trade-off that matters most is usually whether you need to control layout.

A pipeline is trustworthy when four things hold: the source of truth is text, the render is deterministic, the export is committed, and a check fails the build when export and source disagree. A fifth property, a review a human actually performs, stops the other four becoming theatre. This repository is one implementation of that shape, not the only correct one.

**A register lists every figure.** `DIAGRAM_REGISTER.md` holds a row per figure with identifier, chapter, title, purpose, audience, notation, source path, export path, status and owner, added before the source file exists. `scripts/check-diagram-register.py` fails on a malformed row, a duplicate identifier, a chapter column disagreeing with the identifier, an invalid status, or a figure claiming `Review` or `Exported` status whose source or export file is missing.

**Renderers regenerate exports from source.** `scripts/render-plantuml.ps1` renders every `.puml` file to SVG and `scripts/render-mermaid.ps1` does the same for `.mmd` files, while `scripts/render-drawio-diagrams.py` and `scripts/render-bpmn-diagrams.py` read the editable mxGraph and BPMN interchange sources and draw SVG directly, so the published image is generated rather than screenshotted. `scripts/render-all-diagrams.ps1` runs them and fails if any renderer fails. Determinism is a requirement: the draw.io renderer selects fonts explicitly, preferring Arial with DejaVu Sans as a fallback, and fails loudly rather than substituting an unknown font.

**A validator fails the build.** `scripts/validate-diagrams.py` checks required directories and style files, confirms every diagram specification carries its thirteen required headings, and rejects unversioned remote includes. Staleness is caught differently: continuous integration re-renders every diagram, then runs `git diff --exit-code` over the export directories. If a source changed and the committed export did not, the working tree differs and the job fails.

**Exports are measured, not admired.** `scripts/audit-diagram-exports.py` parses each published SVG and reports canvas size, the point size the smallest text will have at the target page width, clipped text, labels wider than their element, connector labels covering other text, overlaps and crossings, exiting non-zero on findings. The audit bounds the visual review rather than replacing it, because a figure with no findings can still answer the wrong question.

A team using Structurizr would keep this shape and change the middle: `workspace.dsl` as source, the Structurizr command-line tool as renderer, the same register, diff gate and audit around it.

## Worked example

Start with the Simple Online Store. One small architecture, a Customer, the Online Store and the Payment Provider System, appears above in three languages. The Mermaid block needs no build. The PlantUML file renders any of nine UML types with one command. The Structurizr workspace is the only one where adding a container view means writing a view rather than redrawing boxes.

Now take a governed Horizon Bank figure through the pipeline. The subject is payment initiation traceability, connecting process `HB-PROC-120` to applications `HB-APP-033` Payment Initiation Service and `HB-APP-034` Payment Orchestration.

1. **Register first.** A row is added with the next unused identifier, approved title, purpose, audience, notation, intended source and export paths, status `Planned` and an owner. A planned row is not yet required to have files.
2. **Specify before drawing.** A specification with the thirteen required headings states the question the figure answers, its scope, exclusions and accessibility requirements. Only the author may approve it.
3. **Write the source.** A `.puml` file named after the identifier opens with the pinned style include and a title matching the register. Labels carry governed identifiers, so a reader can trace `HB-APP-034` to the application catalogue rather than guessing from a box name.
4. **Render and commit.** `scripts/render-all-diagrams.ps1` regenerates the SVG. Source and export go into one commit and the row moves to `Review`. It cannot move to `Approved`, because the register check rejects that.
5. **Let the checks run.** The register check now requires both files, and the re-render and diff step confirms the committed SVG is what the source produces on a clean machine.
6. **Audit and review.** The export audit reports smallest placed text, clipped or covered labels, overlaps and crossings, and fails on findings. A human then confirms arrow directions match the interface catalogue, that the legend separates governed traceability from candidate reference mappings, and that the figure answers its specified question.

The failure this catches is mundane. Someone corrects an arrow, previews it locally, and commits only the `.puml` file. The published picture still shows the old arrow, and without the diff step, that survives to print.

## Quick-reference summary

| Volatile fact | Value on 2026-08-06 | Where to re-check |
|---|---|---|
| PlantUML licence and runtime | GPL version 3 or later; Java 11 minimum | plantuml.com |
| Mermaid licence | MIT | The Mermaid repository |
| Camunda Desktop Modeler | 5.49.0, released 14 July 2026 | camunda.com |
| Archi and its ArchiMate support | 5.9.0, 14 April 2026, supporting ArchiMate 3.2 | archimatetool.com |
| Current ArchiMate specification | ArchiMate 4, published 27 April 2026 | The Open Group library |
| Current UML and BPMN specifications | UML 2.5.1, 2017; BPMN 2.0.2, 2014 | omg.org/spec |
| Structurizr product line | Cloud end of life announced; vNext introduced | structurizr.com |
| Draw.io licence | Apache License 2.0 | drawio.com |

| Need | Reasonable first choice | What the pipeline must gate |
|---|---|---|
| A five-box flow inside a Markdown page | Mermaid | Nothing if it renders inline; pin the renderer if exported |
| UML and C4 figures in a documentation repository | PlantUML with pinned style and macros | Re-render and diff; no unversioned includes |
| One C4 model with several consistent views | Structurizr DSL | Export from the workspace; commit the diagrams |
| A process to be validated or executed | Camunda Modeler saving standard BPMN XML | Validation in the modeller; interchange tested |
| A governed ArchiMate model with several authors | Archi with coArchi, or a repository tool | Conflict handling; Open Exchange export kept |
| A hand-laid capability map or roadmap | Draw.io | Uncompressed XML committed with the export |

## Key takeaways

- Ask where the model lives before asking what the tool can draw: a repository renames an element once, a drawing tool makes you find every copy.
- Diffability is a review property, not a storage property. Draw.io and BPMN files are XML and still produce diffs dominated by coordinates.
- The gate that keeps a book honest is the re-render and compare step. An existence check passes happily for a stale image.
- Tool support lags specifications by design: Archi supported ArchiMate 3.2 while ArchiMate 4 was published, so confirm implemented versions before promising conformance.
- A valid BPMN file is not automatically portable, because executable behaviour rides on vendor extension elements.
- Pin everything affecting appearance, or published figures will change with no commit that explains why.
- An automated export audit bounds the visual review; treating a green build as approval is how weak figures reach print.
- Every version number here may be wrong by the time you read it. Record access dates and re-check.

## Practical exercise

Your team keeps twelve architecture diagrams in a shared drive as exported images. The originals for four are missing, two contradict each other about which service owns customer consent, and the last review consisted of one person saying the pictures looked fine.

Design a replacement toolchain in one page. Choose a tool for each need and justify it in one sentence: a C4 container view that must stay consistent with a context view; a payment exception process operations will validate; a capability heat map for a board pack; three small flows belonging inside existing Markdown documents. Then define the pipeline: register columns, render command, the check that fails the build when an export is stale, and two things a human must confirm that no script can.

A strong answer picks a model-based tool where consistency across views is the stated problem and a canvas tool where deliberate layout is the stated problem, rather than one tool for everything. It keeps source in text, commits the generated export beside it, and gates on re-rendering and comparing rather than on a file existing. Its register keeps identifier, source path, export path, status and owner. It names human duties such as confirming the figure answers its stated question and that ownership shown matches the governed catalogue. A weak answer standardises on one tool, keeps exports without sources, or treats a passing pipeline as approval.

## Review checklist

- [ ] Each diagram has one editable source under version control, in text wherever the notation allows.
- [ ] Every figure has a register row with a stable identifier, source path, export path, status and owner.
- [ ] The published export is generated by a recorded command, not screenshotted.
- [ ] Renderer, macro library, style include and fonts are pinned, with no unversioned remote include.
- [ ] Continuous integration re-renders every diagram and fails when a committed export differs.
- [ ] Reviewers see both the source diff and the resulting image in the same change.
- [ ] Semantic BPMN and DMN models are produced in a modeller that can validate them.
- [ ] Claimed specification conformance matches the version the tool implements.
- [ ] Interchange assumptions, such as XMI or the ArchiMate Open Exchange format, have been tested.
- [ ] Volatile facts, including versions and licences, carry an access date and a source.
- [ ] Accessibility is checked on the export: contrast, text size, and meaning not carried by colour alone.
- [ ] A human has confirmed that each figure answers the question its specification states.

## References and further reading

- [PLANTUML-DOCS-2026] PlantUML project, *PlantUML documentation*, plantuml.com, accessed 6 August 2026. Supports the diagram types, GPL version 3 or later licence, Java and Graphviz requirements and the Smetana pragma; informative.
- [MERMAID-DOCS-2026] Mermaid project, *Mermaid documentation and repository*, mermaid.js.org, accessed 6 August 2026. Supports the MIT licence, browser rendering, diagram types and the separate command-line project; informative.
- [STRUCTURIZR-DOCS-2026] Structurizr, *DSL reference and cookbook, export reference, Lite documentation and home page*, structurizr.com, accessed 6 August 2026. Supports the workspace structure, DSL example, export formats, Lite single-user warning and the cloud end-of-life and vNext notices; informative.
- [DRAWIO-DOCS-2026] draw.io, *diagrams.net site and configuration documentation*, drawio.com, accessed 6 August 2026. Supports the Apache License 2.0 statement, deployment options, XML storage and the `compressXml` default; informative.
- [CAMUNDA-MODELER-DOCS-2026] Camunda, *Modeler download page and Desktop Modeler documentation*, camunda.com, accessed 6 August 2026. Supports the BPMN, DMN and forms scope, file associations and recorded version; informative.
- [ARCHI-DOCS-2026] Archi project, *Archi site, download and plugins pages*, archimatetool.com, accessed 6 August 2026. Supports the Archi version, its ArchiMate 3.2 support, native format and coArchi behaviour; informative.
- [OPEN-GROUP-ARCHIMATE-EXCHANGE] The Open Group, *ArchiMate Model Exchange File Format*, opengroup.org/xsd/archimate, accessed 6 August 2026. Supports the format's purpose and its 3.1 and 3.2 schemas; normative for the format.
- [OMG-BPMN-MIWG] Object Management Group, *BPMN Model Interchange Working Group*, omgwiki.org/bpmn-miwg, accessed 6 August 2026. Supports the difficulty of BPMN interchange and the published test results; informative.
- [OMG-UML] Object Management Group, *Unified Modeling Language*, version 2.5.1, December 2017. Supports the current UML version and its XMI documents; normative.
- [OMG-BPMN] Object Management Group, *Business Process Model and Notation*, version 2.0.2, January 2014. Supports the current BPMN version and its interchange schemas; normative.
- [C4-OFFICIAL] C4 model, *Official C4 model documentation*, c4model.com, accessed 6 August 2026. Supports notation and tooling independence, the diagram requirements and the container definition including the Docker clarification; authoritative.
- [C4-PLANTUML] C4-PlantUML project, *C4-PlantUML library*, version 2.9.0. Supports the C4 macro approach and local pinning; informative.
- [STRUCTURIZR-C4] Structurizr, *Structurizr documentation*. Supports the model-and-views approach to C4 tooling; informative.
- [OPEN-GROUP-ARCHIMATE-4] The Open Group, *ArchiMate 4 Specification*, 27 April 2026. Supports the current ArchiMate version; normative.
- [OPEN-GROUP-ARCHIMATE-3.2] The Open Group, *ArchiMate 3.2 Specification*, October 2022. Supports the version current tools implement; normative for that version.
- [ARCHIMATE-TOOL-GUIDANCE-2026] Archi project, Sparx Systems and others, *Official ArchiMate tool and certification pages*, accessed 30 June 2026. Supports the tool categories and repository tools such as Enterprise Architect; informative.
- [BPMN-TOOL-GUIDANCE-2026] Camunda, Bizagi and others, *Official BPMN tool pages*, accessed 30 June 2026. Supports the semantic modeller versus drawing tool distinction; informative.
- [W3C-WCAG-2.2] World Wide Web Consortium, *Web Content Accessibility Guidelines 2.2*, 5 October 2023. Supports the contrast and non-colour criteria applied to exports; normative for web content, applied informatively.
