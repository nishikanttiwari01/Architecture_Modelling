# FIG-61-01. A diagrams-as-code pipeline, and what fails without each stage

## Purpose

Show the five stages of a reproducible figure pipeline, and justify each by naming the failure that appears without it.

## Audience

Architects and engineers setting up a documentation toolchain.

## Question answered

What does a reproducible diagram pipeline consist of, and why is each stage worth building?

## Notation

Draw.io conceptual band view. This is an explanatory reference figure rather than a formal notation diagram, and it does not claim conformance to any modelling language.

## Required elements

Five pipeline stages in order. Beneath each, the failure that occurs when that stage is absent. A band comparing three source-format families. A volatility warning about tool versions.

## Required relationships

Directed arrows between consecutive pipeline stages. Each failure card sits beneath the stage it belongs to and carries no arrow, because it is a consequence rather than a step.

## Main flow or structure

Left to right across the pipeline, then down to the format choice made once at stage one.

## Alternative and exception flows

The failure row is the alternative path: it describes the observable state of a team that skipped that stage.

## Scope

The toolchain around figures.

## Exclusions

Notation syntax. Specific product recommendations, which age quickly and are marked as volatile in the figure itself.

## Accessibility requirements

Colour is a redundant cue only. Every band states its meaning in its heading text, so the figure can be read in greyscale and by readers whose colour perception differs. Smallest text is 13 units against a 12 unit floor for relationship labels and notes. Text contrast is at least 4.5 to 1 against the fill behind it. A closing note inside the figure explains how it should be read.

## Source references

Official documentation for PlantUML, Mermaid, Structurizr, Draw.io, Camunda Modeler and Archi, each accessed on 2026-08-06. The pipeline shape is the author recommendation.

## Chapter placement and publication caption

Chapter 61. Caption: Figure FIG-61-01. A diagrams-as-code pipeline, and what fails without each stage.

## Page target

Two-page landscape spread. Final placement remains subject to the publication layout review.

## Review criteria

The figure answers its stated question without help from the chapter text. Every band heading names its own meaning. No text is clipped or overlapped. No connector label covers other text. Smallest text is at least 12 units. Contrast is at least 4.5 to 1. The figure remains readable in greyscale. Status finishes at Review and never at Approved.
