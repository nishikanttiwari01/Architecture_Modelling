# Source Note: STRUCTURIZR-DOCS-2026

## Bibliographic details

- Organisation or author: Structurizr (Simon Brown)
- Title: Structurizr DSL language reference, DSL cookbook, command-line export reference, Structurizr Lite documentation and product home page
- Version: Current public documentation
- Publication date: Not stated
- Access date: 2026-08-06
- URL or identifier: https://structurizr.com/, https://docs.structurizr.com/dsl/language, https://docs.structurizr.com/dsl/cookbook/workspace/, https://docs.structurizr.com/dsl/cookbook/system-context-view/, https://docs.structurizr.com/cli/export, https://docs.structurizr.com/lite
- Source type: Official guidance

## Supported claims

- Claim: A Structurizr workspace wraps a software architecture model (elements and relationships) and views, with `model`, `views` and `configuration` blocks.
- Claim: The DSL uses `person`, `softwareSystem`, `container` and `component` in the model block, assigns identifiers with `=`, and expresses relationships with `->`.
- Claim: The documented system context view example is:

  ```text
  workspace {

      model {
          u = person "User"
          s = softwareSystem "Software System"

          u -> s "Uses"
      }

      views {
          systemContext s {
              include *
              autoLayout lr
          }
      }

  }
  ```

- Claim: The Structurizr command-line `export` command supports plantuml, plantuml/structurizr, plantuml/c4plantuml, mermaid, websequencediagrams, dot, ilograph, d2, json, theme and static, plus custom exporters.
- Claim: Structurizr Lite is a free and open-source version for viewing and editing diagrams, documentation and decision records defined via a DSL or JSON workspace, run as a Docker image or a Spring Boot application.
- Claim: Structurizr Lite is designed for a single person, has no built-in collaboration features, and its documentation warns that concurrent access to the same folder may corrupt workspace content or lose diagram layout.
- Claim: As at the access date, the Structurizr home page named Playground, Local, Server and MCP options and linked to a cloud service end-of-life announcement, an introduction to Structurizr vNext, and a migration guide.
- Intended chapter(s): 61
- Normative or interpretive: Informative product documentation.

## Relevant summary

Structurizr is presented as the original tool for the C4 model. Its distinguishing property is that a single workspace holds one model from which several views are derived, rather than a set of independent diagram files. The command-line tool can export a workspace to several other formats, which reduces lock-in. Structurizr Lite is the free single-user option, explicitly not for concurrent team use. The commercial product line was visibly in transition on the access date, with an announced cloud service end of life and a successor named vNext, which is why the chapter directs readers to the site rather than freezing product names or dates.

## Terminology and version notes

The chapter asserts no Structurizr version number. The cloud end-of-life and vNext statements are recorded as "as at the access date" because they are announcements whose detail sits in linked external posts that were not fetched.

## Copyright or reuse notes

The DSL example above is a minimal reference snippet reproduced from the official cookbook for verification purposes. The chapter's own listing is an original Online Store example written in the same documented pattern rather than a copy.

## Verification status

Checked
