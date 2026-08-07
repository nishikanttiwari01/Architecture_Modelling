# FIG-59-01. What a figure must survive before it is published

## Purpose

Separate the quality checks that need human judgement from those a script can enforce, and put them in an order that fails cheaply.

## Audience

Anyone reviewing or publishing an architecture figure.

## Question answered

Is this figure good enough to publish, and which parts of that judgement can I automate?

## Notation

Draw.io conceptual band view. This is an explanatory reference figure rather than a formal notation diagram, and it does not claim conformance to any modelling language.

## Required elements

Four ordered gates. Within each gate, the specific checks. A right-hand column marking each gate as judged, measured, or partly measured. A closing band on what a failure means.

## Required relationships

Directed arrows between consecutive gates, and a dashed arrow from the final gate to the failure-handling band.

## Main flow or structure

Top to bottom. A figure must pass a gate before the next gate is worth applying.

## Alternative and exception flows

The closing band distinguishes a Gate 1 failure, which requires rethinking the figure, from a Gate 3 failure, which usually requires only a redraw at a larger size.

## Scope

Quality of one finished figure.

## Exclusions

Whether the figure should exist at all, which Chapter 57 covers. Repository-level currency, which Chapter 63 covers.

## Accessibility requirements

Colour is a redundant cue only. Every band states its meaning in its heading text, so the figure can be read in greyscale and by readers whose colour perception differs. Smallest text is 13 units against a 12 unit floor for relationship labels and notes. Text contrast is at least 4.5 to 1 against the fill behind it. A closing note inside the figure explains how it should be read.

## Source references

The contrast values shown are the Web Content Accessibility Guidelines 2.2 thresholds for normal text and for meaningful graphical parts. Applying them to a printed figure is a recommendation of this book and is not conformance to that standard, which governs web content.

## Chapter placement and publication caption

Chapter 59. Caption: Figure FIG-59-01. What a figure must survive before it is published.

## Page target

Two-page landscape spread. Final placement remains subject to the publication layout review.

## Review criteria

The figure answers its stated question without help from the chapter text. Every band heading names its own meaning. No text is clipped or overlapped. No connector label covers other text. Smallest text is at least 12 units. Contrast is at least 4.5 to 1. The figure remains readable in greyscale. Status finishes at Review and never at Approved.
