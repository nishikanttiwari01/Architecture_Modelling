---
title: "Preface"
status: "Ready for Author Approval"
author: "Nishikant Tiwari"
last_updated: "2026-08-09"
---

# Preface

<!-- AUTHOR: opening scene needed here, 150 to 250 words, replacing this paragraph.
     A specific meeting where a diagram failed. Who was in the room, what was on the
     screen, what question was asked that the picture could not answer, and what the
     consequence was. Anonymise the client, never the detail. This is the first thing
     an acquisitions editor reads, and it has to be a scene rather than a thesis.
     Logged in reviews/remediation/AUTHOR-INPUT-NEEDED.md. -->

Somewhere in most organisations there is a folder of architecture diagrams that nobody trusts. It has a system landscape drawn for a funding paper three years ago, a sequence diagram from an integration that was later rebuilt, four versions of the same context diagram with different boxes, and a network drawing that was accurate on the day the data centre opened. Everyone knows the folder is unreliable. Nobody knows which parts.

That folder is not the result of laziness. It is the result of drawing without deciding. Someone asked for "an architecture diagram", so somebody drew one. No one asked what question it had to answer, who had to read it, what decision waited on it, or what it deliberately left out. A diagram drawn without those four answers cannot be maintained, because there is no test for whether it is still right.

This book is about the decision that comes before the drawing.

## What this book is for

Most architecture modelling books do one of two things. They teach a single notation in depth, or they teach architectural thinking with diagrams as illustration. Both are useful. Neither answers the question practitioners actually get stuck on, which is not "how do I draw a sequence diagram?" but "the programme wants to know whether this integration is safe to build, and I have eleven notations and four days".

So this book teaches selection first and notation second. Every chapter in Part III begins with an architecture question and works towards an answer that is allowed to be "no diagram, write it down instead". Chapter 58 gives eight recurring project contexts a default set of diagrams, and, more usefully, tells you what to refuse to draw and why. That refusal is the part most books skip. A model you do not draw costs nothing to maintain and cannot go stale.

The second thing this book does that others do not is carry one worked example the whole way. Horizon Bank is a fictional full-service bank with a governed catalogue: ninety logical applications, a hundred and six typed interfaces, controlled identifiers, a decision log, a coverage matrix and traceability that runs from a stated need through requirements, quality attributes, constraints, decisions and verification. When Chapter 12 draws a threat model and Chapter 47 discusses financial crime controls, they are describing the same bank, and the identifiers match. You can follow one payment, one account, one control from the business architecture down to the deployment view.

I made that choice because the most common complaint about architecture books, in review after review, is that the examples are disconnected fragments. A diagram of a fictional online store on page 90 teaches the notation and nothing about how architecture accumulates. Consistency across six hundred pages is expensive to maintain, and it is the main reason this book took as long as it did.

## Who it is for, and who it is not for

This book is for the person who has been handed architectural responsibility without a formal architecture training route: a senior developer moving into solution design, a business analyst who has started drawing systems, a technical lead whose team keeps asking for a diagram, an enterprise architect who knows one notation deeply and is exposed on the others. It assumes you can read code, understand what a database and an API are, and have sat through a design discussion that went badly.

It is also for people preparing for BIAN work in banking, which is why Part V is as long as it is and why the banking material is specific rather than illustrative.

It is not for two groups. It is not for someone looking for a formal treatment of architecture as an academic discipline; Bass, Clements and Kazman do that properly and this book does not compete with it. And it is not for someone who wants to be told there is one right notation. Several chapters end by recommending a different notation from the one they just taught.

## How the book is organised

Part I builds vocabulary and teaches you to read a diagram before judging it. Part II teaches the notations themselves: UML, C4, BPMN, ArchiMate, data modelling, decision modelling, domain and event modelling, infrastructure and security. Each of those chapters includes a notation plate whose only job is to show you the symbol set, because a book that explains what a gateway means without showing you the marker has not taught you the notation.

Part III is the selection part, one chapter per architecture need. Part IV follows the architecture lifecycle from discovery to operations, tied to a traceability spine. Part V is Horizon Bank, worked domain by domain, and mapped to BIAN Service Domains. Part VI is reference material you can use at a desk: decision trees, minimum sets, quality rules, mistake catalogues, review checklists and repository practice. Chapter 64 closes the book on modelling systems that contain AI, and on governing models that an AI drafted.

You do not need to read it in order. Part VI is written to be raided.

## How to practise while reading

Reading about modelling produces the illusion of competence faster than almost any other subject, because the diagrams look obvious once drawn. The exercises at the end of each chapter are built so that the answer is not contained in the question: most ask you to choose between two defensible options and justify the choice, or to find a planted fault.

Have three things to hand. A drawing tool you already know, because learning a tool and a notation at once means learning neither. A real system you understand well, ideally one you have worked on, because modelling something you know exposes your gaps faster than modelling an example. And somewhere to write decisions down, even a text file, because roughly half the value in this book is in the records that sit beside the diagrams rather than in the diagrams.

## About the author

<!-- AUTHOR: biography needed here, at least 150 words, replacing this paragraph.
     Years in the work, the domains and the kinds of estate, the sorts of organisation,
     and at least two particulars a reader could not have guessed: a system that went
     wrong, an argument you lost, a decision you now think was mistaken. Generic
     seniority claims are worse than none. This is the commercial case for the book
     to a reader who has never heard of you.
     Logged in reviews/remediation/AUTHOR-INPUT-NEEDED.md. -->

## How this book was produced

This book was written with AI assistance, and I would rather tell you that here than have you infer it later.

<!-- AUTHOR: production disclosure needed here, 200 to 350 words, replacing this
     paragraph. State plainly what was researched, drafted, verified and decided, and
     by whom. Facts a reviewer can already check: DIAGRAM_REGISTER.md records Claude as
     the owner of seven Part VI figures, and the repository contains an AGENTS.md.
     Say what you personally verified against primary sources, what you did not, and
     where a reader should be sceptical. Chapter 64 works the same material as a case
     study; this section only needs to be honest, not complete.
     Logged in reviews/remediation/AUTHOR-INPUT-NEEDED.md. -->

The apparatus behind the book is unusual and worth describing, because it is also the subject of Chapter 63. Every cited source has a key and a register entry recording its version and the date it was last checked. Every figure has an identifier, a specification written before the source file, and a status. Every material choice has a numbered decision record. The Horizon Bank catalogues are validated by scripts that fail on a malformed identifier, a duplicate, or a relationship pointing at a type that is not permitted.

That machinery caught real errors. It also produced its own failure modes, and the honest ones are worth naming: fourteen chapters at one point asserted that no diagram source had been created while embedding rendered figures, and a discipline of recording deferred work hardened into a habit of writing about gaps instead of closing them. Both were caught in editorial review. Chapter 64 treats these as the case study they are, because a book that teaches governance of AI-drafted models and hides its own governance failures would be worth very little.

## One thing this book does not cover

It does not teach you to model organisations, incentives or politics, and those decide the fate of more architectures than any technical property. When a diagram is rejected, the reason is often that it makes an ownership boundary visible that somebody preferred to leave vague. This book will help you see that moment clearly and give you the vocabulary to name it. It will not tell you what to do next. I do not know a book that does.
