# FIG-57-01. Question-first diagram selection path

## Purpose

Show the five decisions a modeller makes, in order, before drawing anything, so that notation is chosen from the question rather than from habit or tooling.

## Audience

Beginner and intermediate architects, business analysts and delivery leads who must decide what to draw.

## Question answered

Given an architecture question, which single diagram should I draw, at which abstraction level, in which notation?

## Notation

Draw.io conceptual band view. This is an explanatory reference figure rather than a formal notation diagram, and it does not claim conformance to any modelling language.

## Required elements

Five ordered step bands. Within each band, the concrete choices available at that step. An explicit stop condition at step one, and an explicit prohibition at steps four and five.

## Required relationships

Directed arrows between consecutive step bands only. No arrows within a band, because the options inside a step are alternatives rather than a sequence.

## Main flow or structure

Top to bottom, one band per step, read once for each figure the reader intends to draw.

## Alternative and exception flows

Step one carries the stop condition: if no decision is blocked, draw nothing. Step four carries the single-notation rule. Step five forbids answering a second question by adding detail to the first figure.

## Scope

The selection decision only.

## Exclusions

Notation syntax, which Part II teaches. Quality of the finished figure, which Chapter 59 covers. Tooling, which Chapter 61 covers.

## Accessibility requirements

Colour is a redundant cue only. Every band states its meaning in its heading text, so the figure can be read in greyscale and by readers whose colour perception differs. Smallest text is 13 units against a 12 unit floor for relationship labels and notes. Text contrast is at least 4.5 to 1 against the fill behind it. A closing note inside the figure explains how it should be read.

## Source references

Chapters 2 and 57 and Part III of this book. ISO/IEC/IEEE 42010 supplies the view and viewpoint vocabulary; the ordering of the steps is the author recommendation, not a requirement of that standard.

## Chapter placement and publication caption

Chapter 57. Caption: Figure FIG-57-01. Question-first diagram selection path.

## Page target

Two-page landscape spread. Final placement remains subject to the publication layout review.

## Review criteria

The figure answers its stated question without help from the chapter text. Every band heading names its own meaning. No text is clipped or overlapped. No connector label covers other text. Smallest text is at least 12 units. Contrast is at least 4.5 to 1. The figure remains readable in greyscale. Status finishes at Review and never at Approved.
