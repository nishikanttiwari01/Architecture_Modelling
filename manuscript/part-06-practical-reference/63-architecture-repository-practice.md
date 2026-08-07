---
title: "Building and Maintaining an Architecture Repository"
chapter: 63
part: "part-06-practical-reference"
status: "Ready for Author Approval"
author: "Nishikant Tiwari"
last_updated: "2026-08-06"
---

# 63. Building and Maintaining an Architecture Repository

## Chapter purpose

Show how to organise, govern and maintain architecture knowledge so that it stays true. Repositories rarely fail because the diagrams were badly drawn. They fail because, two years in, nobody can say which artefact is current, who owns it, or what evidence supports it. This chapter is about preventing that particular death.

## Reader outcomes

By the end of this chapter, you should be able to:

- lay out a repository so that an artefact's location follows from its kind;
- design identifiers that survive renames, reorganisations and rewrites;
- build a traceable chain from a business outcome to the evidence behind it;
- separate the original Architecture Decision Record (ADR) pattern from later extensions;
- run status and ownership vocabularies without conflating them;
- choose which rules are worth automating, and know what each check costs; and
- retire an artefact without making the current view ambiguous.

## Prerequisites and dependencies

Chapter 61, *Modelling Tools and Diagrams as Code*, covers the tooling that produces artefacts, and Chapter 62, *Architecture Review Checklists*, covers judging one artefact. This chapter keeps a whole body of work trustworthy over years, drawing on Chapter 23, *Modelling Decisions and Business Rules*, and Chapter 30, *Change and Migration*.

## Required models and artefacts

A working repository needs a directory convention, an identifier scheme, registers for artefacts, sources and decisions, a status and ownership model, a review record per deliverable, and executable checks. Diagrams are the visible part and the smallest part.

## Worked examples

This book's own Git repository is the primary example, because it is a real architecture repository validated on every push. Horizon Bank supplies the traceability chain from `examples/horizon-bank/`.

## Source requirements

Nygard's original ADR article establishes what that pattern specifies, and the MADR template shows which fields arrived later. RFC 2026 supplies a precedent for supersession. The layout, identifier rules, status transitions and automation classes are author recommendations.

## Repository structure

A layout answers one question: given a thing, where does it live? If two contributors would file the same artefact differently, the layout has failed, and search will not rescue it.

Four separations do most of the work. Registers sit apart from artefacts, because a register is a set of facts *about* things and must be readable when the things are not. Editable source sits apart from generated exports, because an export is a build product that must never be hand-edited. Evidence sits apart from claims. Rules sit apart from content, so they are discoverable by whoever is about to break them.

```text
architecture-repository/
├── AGENTS.md                    # how contributors and tools must behave here
├── STATUS.md                    # one row per deliverable: status, owner, next action
├── DECISIONS.md                 # the decision log
├── DIAGRAM_REGISTER.md          # one row per figure
├── SOURCE_REGISTER.md           # one row per cited source
├── GLOSSARY.md                  # controlled terms and cautions
├── manuscript/                  # the narrative deliverables, by part
├── examples/horizon-bank/       # governed catalogues: capabilities, processes,
│                                # applications, interfaces, controls, coverage
├── diagrams/
│   ├── specifications/          # what each figure must show, written before it is drawn
│   ├── source/                  # plantuml, bpmn, dmn, drawio, mermaid, archimate
│   ├── lib/                     # version-pinned third-party libraries
│   └── exported/svg/            # generated; reproducible; never edited by hand
├── research/<topic>/            # one source note per cited source
├── reviews/chapter-gates/       # CH-NN-quality-gate.md, one per deliverable
├── templates/                   # the shape every new artefact starts from
└── scripts/                     # the validators that enforce all of the above
```

Prefer source a machine can read. Storing a process as Business Process Model and Notation (BPMN) interchange XML, as this repository does, keeps it queryable and re-renderable; storing the same process as a picture does not [OMG-BPMN].

## Naming and identifiers

An identifier is the only thing in a repository allowed to be permanent. Titles improve, files move, owners change roles, folders get reorganised. If references point at any of those, they rot silently.

The move that makes this work is separating identifier from slug. `FIG-41-02` is the identifier; `cross-border-payment-fx-sequence` is the slug, rewritten whenever the subject is better described. The file name carries both, so a browsing human gets meaning and a machine following a reference gets stability.

| Identifier | Pattern | Names | Allocated by | Slug may change | Identifier may change |
|---|---|---|---|---|---|
| Figure | `FIG-<chapter>-<sequence>` | One figure, for its whole life | Register row, before drawing | Yes | No |
| Catalogue record | `HB-<TYPE>-<number>` | One governed element, such as `HB-CAP-051` | The owning catalogue | Yes | No |
| Decision | `DEC-<number>` | One decision, including rejected ones | Decision log | Yes | No |
| Source | `<ORG>-<SUBJECT>-<VERSION>` | One cited edition, such as `OPEN-GROUP-ARCHIMATE-4` | Source register | Not applicable | No |

Five rules keep identifiers stable.

**Never reuse a retired identifier.** Nygard's original ADR article is explicit that records are numbered sequentially and monotonically and that numbers will not be reused [NYGARD-ADR-2011]. Reuse is uniquely destructive: every historical reference still resolves, but now to the wrong thing, and nothing reports an error.

**An identifier is not a version.** `HB-APP-034 Payment Orchestration` keeps its identifier as its definition matures. Change is expressed through record status, architecture state and decision records.

**Do not encode facts that change.** The figure scheme here encodes the chapter, which carries a real cost: renumber a chapter and the identifiers either mislead or must be reissued. That is tolerable only because this book's chapter numbering is itself governed.

**Fix case and separators so a regular expression can find every reference.** The Horizon Bank validator matches `HB-[A-Z]+-[0-9]{2,3}` and rejects two habits that defeat traceability: abbreviated forms such as `CAP-051`, and prose ranges such as "HB-CAP-050 to 059". A range cannot be resolved by a machine, so it cannot take part in impact analysis.

**Allocate before the artefact exists.** `DIAGRAM_REGISTER.md` tells contributors to add a row before creating a figure. Allocating on creation is what makes duplicates possible.

That last risk is not hypothetical. At the time of writing, `DECISIONS.md` holds two records numbered `DEC-027`, two numbered `DEC-028`, and further collisions at `DEC-029`, `DEC-030` and `DEC-031`, each pair covering a different subject. Across every row of its diagram register, by then more than 140, not one figure identifier is duplicated. The difference is not care. It is that `scripts/check-diagram-register.py` fails the build on a duplicate figure identifier, and nothing checks the decision log.

## Traceability

Traceability is the ability to walk from an outcome to the evidence behind it, one qualified link at a time. It supports navigation, impact analysis and review. It does not prove anything is correct, and pretending otherwise is how traceability matrices lose their audience.

The chain below is reproducible from `examples/horizon-bank/`, and it is assembled in one row, `HB-COV-010`, of `coverage-matrix.csv`. That single row is what makes it auditable rather than anecdotal.

| Step | Identifier | Record | Where the link lives |
|---|---|---|---|
| Business outcome | `HB-VS-04` | Execute and Settle Transaction | `value-streams.md` |
| Protected operation | `HB-CRIT-02` | Make a Time-Critical Payment | `critical-operations.md` |
| Capability | `HB-CAP-050`, `HB-CAP-051` | Payment Management; Payment Initiation | `capabilities.md`, parent link |
| Process | `HB-PROC-04`, `HB-PROC-120` | Execute and Settle Payments; Initiate, Validate and Route a Payment | `processes.md`, parent link |
| Accountable unit | `HB-ORG-28` | Payment and Card Operations | `organisation-and-roles.md` |
| Application | `HB-APP-033` | Payment Initiation Service | `applications.md` |
| Interface | `HB-INT-023`, `HB-INT-036` | Retail Payment Initiation; Accepted Payment Command | `interfaces.md`, producer and consumer columns |
| Diagram | `FIG-41-01`, `FIG-41-02` | Payments landscape; cross-border payment sequence | `DIAGRAM_REGISTER.md` |
| Decision | `DEC-031` | Govern Horizon Bank as a full logical application estate | `DECISIONS.md` |
| Evidence | `HB-SOR-08`, `HB-CTRL-15`, `HB-REC-013` | Instruction authority; idempotency control; clearing reconciliation | `systems-of-record.md`, `controls.md`, `reconciliations.md` |

Three properties make the chain worth having. Each hop is **typed**: the validator lets an interface relate only to applications, data domains, external networks, products, processes and value streams, so a nonsense link fails instead of sitting quietly. Each hop is **directional**: `HB-INT-023` names `HB-APP-033` as producer and `HB-APP-002` as consumer, which is what answers "what breaks if this changes". And each **absent** hop is written down: `HB-COV-010` records `Pending` where a join does not yet exist, so a gap is a stated fact rather than an inference from silence.

The chain also crosses time. `HB-INT-036` carries architecture state `Target` and record status `Proposed`, while `HB-INT-023` is `Current`, so a reader sees where the trace leaves today's bank and enters an intention.

Standards supply vocabulary rather than content: architecture descriptions, views and correspondences [ISO-42010]; the requirement-to-evidence relationship [ISO-IEC-IEEE-29148-2018]. Supervisory expectations for risk data lineage give traceability a commercial reason to exist in banking [BCBS-239]. Where a record carries a candidate BIAN mapping, the version is pinned to Service Landscape 14.0 and the mapping stays `Unverified` until checked [BIAN-SERVICE-LANDSCAPE-14].

## Decision records

A decision record answers what no diagram answers: why is it like this, and what did we accept in exchange?

Michael Nygard's 2011 article specifies a short document, one or two pages, in a lightweight text format such as Markdown, held in the project repository at `doc/arch/adr-NNN.md`, one file per decision, numbered sequentially and monotonically with numbers never reused. It defines five sections: **Title** as a short noun phrase, **Context** describing the forces in value-neutral language, **Decision** stated in full sentences and active voice, **Status**, and **Consequences** describing the resulting context. Statuses are proposed, accepted, deprecated or superseded, the last referencing its replacement. A reversed decision is kept and marked superseded, not deleted [NYGARD-ADR-2011].

That is the whole original pattern. Much of what people now believe is "the ADR format" is not in it.

| Field | In Nygard's 2011 article | Later extension |
|---|---|---|
| Title, Context, Decision, Status, Consequences | Yes | Retained by nearly every variant |
| Decision drivers | No | MADR `Decision Drivers` |
| Options with pros and cons | No | MADR `Considered Options`, `Pros and Cons of the Options` |
| How the decision will be confirmed | No | MADR `Confirmation` |
| Date, decision-makers, consulted, informed | No | MADR optional metadata keys |
| Related decisions or files | No | Local variants, including this repository |

Those extensions come from templates such as MADR, version 4.0.0, released on 2024-09-17, which also renames the outcome section and moves metadata into optional front matter [MADR-4.0.0]. They are often worth having. They are simply not attributable to the original.

This repository uses a third variant: a single `DECISIONS.md` log of `DEC-NNN` records carrying status, date, owner, context, decision, alternatives, reason, consequences, related files and supersession. One file reads end to end and greps easily. One file per decision reviews better in isolation, conflicts less when several people write at once, and makes duplicate numbering obvious in a directory listing. The duplicate `DEC-027` to `DEC-031` records are the bill for the choice made here.

Whichever variant you adopt, fix the transitions. `Proposed` becomes `Accepted` only by the named authority. `Accepted` never becomes `Rejected`; it becomes `Superseded` by a new record that names it. A rejected option keeps its number and stays in the log, because the reason something was not done is often the most valuable record you own.

## Source management

A claim without a recorded source is an opinion with formatting. The register row is the index; the note is the evidence.

`SOURCE_REGISTER.md` uses nine columns: source key, organisation or author, title, version, publication date, access date, primary topics, note file and status. Two carry most of the weight. **Version** exists because "ArchiMate says" is meaningless without an edition, which is why the register holds ArchiMate 4 as `Recorded` and ArchiMate 3.2 as `Historical` [OPEN-GROUP-ARCHIMATE-4]. **Access date** exists because web-published sources change under a stable URL, so a claim sourced to "current documentation" is only as good as the day someone last looked.

Each source gets a note under `research/<topic>/` stating which claims it supports, for which chapters, and whether the support is normative or interpretive. That last field prevents the commonest source failure, which is not a missing citation but a real citation that does not say what the sentence claims. An instance from this chapter: The Open Group's Architecture Repository content classes were to be described here, but on the access date the published pages redirected to an authentication service, so the claim was dropped rather than sourced from a search-results summary. Metadata needs an owner and a maintenance cycle of its own, exactly like the assets it describes [DAMA-DMBOK2-2017].

## Status and ownership

Most repositories run one status field and quietly overload it. It then has to mean both "how finished is the document" and "does this thing exist in the real world", and it cannot mean both.

| Vocabulary | Applies to | Values | Transition rule |
|---|---|---|---|
| Deliverable status | Chapters and documents | Ten values, Planned through Published | Advance only on the workflow's exit criteria; only the author sets Approved |
| Figure status | Diagrams | Planned, Drafting, Review, Approved, Exported, Deprecated | Review requires an export that exists; Exported means a file exists, not agreement |
| Record status | Catalogue entries | Proposed, Assumed, Current, Active, Retired | Governance of the record, never existence of the thing |
| Architecture state | Catalogue entries | Current, Transition, Target, Not applicable | The real world, never maturity of the record |
| Ownership type | Every owned record | Accountable owner, Steward, Service owner, Control owner | An owner is a named role, never a distribution list |

`HB-APP-034 Payment Orchestration` shows why the separation matters: it is `Target` and `Proposed` at once, meaning the bank has not built it and has not finished governing the record. A single "draft" flag hides one of those facts, and a reader cannot tell which.

Two ownership rules are non-negotiable. No artefact enters without a named accountable owner, and an unowned artefact is escalated rather than tolerated, because the artefact whose owner left the organisation is exactly the one nobody will ever retire [IIA-THREE-LINES-CURRENT].

## Review lifecycle

Review is where truth is renewed. It fails predictably: someone writes "looks fine", and two years later nobody can tell what was inspected.

The fix is a dated gate record per deliverable stating what was checked, with what result, and what remains open. This repository keeps one under `reviews/chapter-gates/` for every chapter. The Chapter 30 gate records the rendered dimensions inspected, that meaning does not depend on colour, that the figure stayed at `Review`, the exact counts each validator returned that day, and one unticked box for outstanding author approval. Numbers and an open item make it evidence rather than reassurance, and accessibility belongs here as a checked property [W3C-WCAG-2.2].

Maintenance is a rhythm, and each line needs a trigger as well as a frequency, because frequency alone degrades into a calendar nobody honours.

| What is reviewed | By whom | How often | Trigger that forces it early |
|---|---|---|---|
| Structure, links, terminology, register consistency | Automated checks | Every push | Any commit |
| Export matches its source | Automated render and diff | Every push | Any change under `diagrams/source/` |
| Figure register rows and captions | Figure owner | Monthly | A figure is added, redrawn or retitled |
| Access dates for "current documentation" sources | Source owner | Half-yearly | Publisher changes a URL, edition or licence |
| Ownership of every register row | Repository owner | Quarterly | A leaver, joiner or reorganisation |
| Records held at `Target` or `Proposed` | Architecture owner | Quarterly | A delivery milestone or a resolving decision |
| Decision log supersession sweep | Decision owner | Quarterly | A new decision on an existing subject |
| Deprecated artefacts still in current views | Repository owner | Half-yearly | A stated removal date is reached |
| One traceability chain audited end to end | Independent reviewer | Annually | An audit, incident or regulatory request |

## Automation

This section decides whether everything above survives contact with a busy quarter. The principle is blunt: **a rule nobody checks is a rule nobody follows**. The evidence is already in this chapter. Figure identifiers are checked and none is duplicated. Decision identifiers are unchecked and five are duplicated. Same repository, same author, same intent, different enforcement.

A check earns its place when it converts a rule into an exit status. Six classes are worth building, roughly in this order of value per hour spent.

| Class | Failure it prevents | Cost to build | What it cannot catch |
|---|---|---|---|
| Link checking | Silent rot after a rename or move | About 50 lines; an afternoon | Whether the target is the *right* target |
| Terminology checking | A wrong idea entering at sentence level | About 40 lines; an afternoon | Meaning; it matches patterns, not claims |
| Structural checking | Artefacts that cannot be found, built or indexed | A few hundred lines; days | Whether the content is any good |
| Register-to-artefact consistency | A register describing things that no longer exist or match | 80 to 300 lines per register; days | Whether a recorded relationship is true |
| Stale-export detection | Readers seeing an older picture than the source | Small script, real toolchain effort | Whether the rendered figure is legible |
| Measured quality audit | Reviews nobody can reproduce | 400 lines and real domain work; weeks | Whether a figure answers its question |

The implementations under `scripts/` are one way to build these, not the only way. `check-links.py` resolves every local Markdown link and rejects any that escapes the repository. `check-terminology.py` enforces British spellings and blocks two dangerous claims outright: equating a BIAN Service Domain with a single deployable unit, and reading a C4 container as a specific containerisation product. It is a handful of regular expressions and cannot understand a sentence, which is exactly why it is cheap enough to run on every commit. That crudeness cuts both ways: this very paragraph had to be reworded because describing the banned claim tripped the rule that bans it.

`check-structure.py` verifies required files, frontmatter keys, agreement between the frontmatter title and the H1, the absence of duplicate headings, and agreement between the plan, the status tracker, the table of contents and the chapters. `check-diagram-register.py` enforces the register contract: ten columns, a unique well-formed figure identifier, a matching chapter column, a permitted status, and, for any figure at `Review` or `Exported`, source and export files that exist. `validate_horizon_bank.py` does the same for the case-study catalogues, checking identifier format, uniqueness, required columns, vocabulary values and the permitted target types of every relationship.

Stale-export detection is the check most teams skip and most need. Here the pipeline renders every diagram from source, then runs `git diff --exit-code` over the export directories, so a committed export that differs from what its source now produces fails the build. Without it, the figure everyone reads drifts away from the source everyone edits, and no reviewer notices, because both look plausible.

The measured quality audit is the most expensive class, worth building last and only where defects are frequent, costly and hard to see. `audit-diagram-exports.py` parses each published SVG and reports the smallest text size at the target page width, text outside the canvas, labels wider than their element, connector labels covering other text, overlapping rectangles, crossings and the worst text contrast ratio. It bounds the visual review rather than replacing it, turning a judgement into a number a different reviewer can reproduce.

Four rules keep a suite honest. Every check must run locally with the command the pipeline uses, or contributors will not run it. A check must be able to fail the build, or it is documentation. Prefer a boring total check to a clever partial one, because partial coverage teaches people that a green run means nothing. And never automate a rule nobody has agreed, because enforcing a preference as a standard is the fastest way to get checks switched off.

## Archiving and deprecation

Here is the question almost everyone gets wrong. An artefact has been replaced. What do you do with it?

Three common answers fail. Deleting it breaks every reference and destroys the rationale behind the replacement. Leaving it unmarked gives the estate two current-looking answers to one question, which is worse than having none. Moving it to an `old/` folder breaks references *and* leaves something that still looks live to anyone landing on it directly.

The correct move is three actions performed together, and it is only correct when all three happen.

1. **Change the status, keep the row.** Set a terminal status in the register with the date, the reason and the replacement's identifier. The row stays for ever, and so does the identifier.
2. **Mark the artefact itself,** because people arrive by link and by search, not through the index. The Internet standards process is the mature precedent: a specification superseded by a more recent one, or otherwise obsolete, is assigned to the `Historic` level, and the series records obsoletes and updates relationships instead of removing text [IETF-RFC-2026]. The old document stays readable at its permanent identifier and cannot be mistaken for current.
3. **Remove it from current views:** navigation, indexes, default listings, minimum diagram sets. Retrieval by identifier continues; discovery by browsing stops. This is the step most often forgotten.

| Disposition | Meaning | Replacement | What a reader must see |
|---|---|---|---|
| Deprecated | Still present and works, but not for new work | A named replacement or a removal date, preferably both | A banner naming that replacement or date |
| Superseded | A specific named artefact replaces it | Mandatory, by identifier | A forward pointer to the successor |
| Retired | No longer in use at all | Optional | The retirement date and the reason |

Deprecation without a named replacement or a removal date is a wish, not a status, and it will still be there in three years. When something is retired with no successor because the question stopped mattering, say so in the reason, or a reader will assume a successor exists and that the repository has lost it.

Keep the evidence after the artefact goes: source notes, reviews and decisions stay, because reconciliation, audit and post-incident analysis all reach backwards. Retention is a separate decision from retirement. Record what may be deleted, by whom, and when.

## Worked example

Horizon Bank adds `HB-INT-036 Accepted Payment Command`, a command interface from `HB-APP-033 Payment Initiation Service` to `HB-APP-034 Payment Orchestration`. The change looks small. Watch what the repository has to do.

The architect adds the interface record with architecture state `Target` and record status `Proposed`, because neither the interface nor its consumer exists in the current estate. She names the owner and records the gap honestly as queue ownership pending, rather than inventing a resolution to make the row look complete.

She then updates `FIG-41-01`, the payments landscape. Because that figure sits at `Review` with a registered source and export, the pipeline re-renders the source and compares it with the committed export. Her first push fails: she edited the Draw.io source and forgot to re-export. Without that check, every reader would have been studying a landscape that no longer matched its source. The validator then rejects her relationship entry, because she wrote `INT-036` instead of `HB-INT-036`, and an abbreviated identifier is invisible to the reference pattern.

A reviewer asks whether `HB-APP-034` is a microservice. That is not a matter of taste: `DEC-031` already records that a logical application must not be read as one deployable service, vendor product, team, database or BIAN Service Domain. He cites the decision instead of relitigating it. `HB-COV-010` still records `Pending` where a governed join does not exist, and she leaves those values alone, because a gap invites work and a guess ends it.

A quarter later the older direct interface is replaced. It is not deleted. Its record moves to `Retired`, names `HB-INT-036` as successor, keeps its identifier allocated for ever, and leaves the current landscape figure while staying retrievable for anyone reconciling last quarter's payments.

## Quick-reference summary

![Four dependent layers of repository practice, from stable identity through to automation, and the rule for superseded artefacts](../../diagrams/exported/svg/FIG-63-01-repository-maintenance-loop.svg)

Figure FIG-63-01. What keeps an architecture repository true over years. The four layers build on each other, which is why automation added before stable identity has nothing dependable to check.

The closing band answers the question most repositories get wrong. A superseded artefact is neither deleted nor left looking current: it is marked superseded and points at whatever replaced it.

If you are starting on Monday, do not begin by drawing. Begin by deciding where things live and what is checked.

| Days | Do this | Not yet |
|---|---|---|
| 1 to 15 | Create the layout and one register. Give every artefact an identifier and an owner, recording some as unowned. | Redrawing or reorganising anything. |
| 16 to 30 | Add link and terminology checks, wired so they can fail a build. Fix what they find. | Checking rules the team has not agreed. |
| 31 to 45 | Write down the identifier rules and status vocabularies, separating record status from architecture state now. | A status value with no transition rule and no owner entitled to apply it. |
| 46 to 60 | Add register-to-artefact consistency. Every row must point at something that exists. | Hand-fixing the register; fix the check first. |
| 61 to 75 | Start the decision log. Backfill only decisions people still argue about, with a supersession field. | A complete decision history. It will not be true. |
| 76 to 90 | Trace one real outcome end to end, recording gaps as `Pending`. Add stale-export detection. | Full coverage. One honest chain beats a matrix nobody trusts. |

After ninety days the repository is not finished. It is maintainable, which is the only state that lasts.

## Key takeaways

- Repositories die from unmaintained truth, not from bad diagrams. The fatal questions are which artefact is current, who owns it, and what evidence supports it.
- An identifier must never be reused and never encode anything that changes. A slug may change freely; that is what it is for.
- A rule nobody checks is a rule nobody follows. This repository proves it: figure identifiers are validated and unique, decision identifiers are unvalidated and five are duplicated.
- Record status and architecture state are different facts. One field cannot carry both.
- Nygard's original ADR pattern specifies only Title, Context, Decision, Status and Consequences. Drivers, options, pros and cons and confirmation are later extensions worth adopting deliberately, not worth misattributing.
- An explicit `Pending` beats a plausible guess, because a recorded gap invites work and a guess closes it.
- Retiring an artefact takes three simultaneous actions: a terminal status with a reason, a mark on the artefact, and removal from every current view.
- Stale-export detection is the cheapest high-value check most teams never build, because a drifting export is invisible to every human reviewer.

## Practical exercise

You inherit a repository of roughly 200 artefacts. There is no register. Files are named things like `payments-v3-final-FINAL.drawio`. Two folders both appear to hold the current payment landscape. The previous architect left eight months ago.

Produce a one-page recovery plan giving: the layout you will impose; one identifier scheme with its reuse rule stated; the first two automated checks and what each prevents; the status vocabulary you will apply to the two competing landscapes; and the exact steps to retire whichever one loses.

Review criteria. A strong answer allocates identifiers before touching content and renames nothing in the first pass. It picks link checking and register-to-artefact consistency first, because the first is nearly free and the second is what makes the register trustworthy. It refuses to decide which landscape is current by inspection, assigns both an owner and a deadline, and escalates if no owner accepts one. It marks the loser `Superseded` with the winner's identifier, keeps the file and identifier permanently, and removes it from navigation. A weak answer starts by redrawing, deletes the duplicate, invents a version-number scheme in place of identifiers, or proposes a tool migration before anyone can say what is current.

## Review checklist

- [ ] Every artefact has an identifier, separate from its title and file path.
- [ ] The reuse rule is stated, and no retired identifier has been reallocated.
- [ ] Each register row points at a file that exists, and each file that should be registered is.
- [ ] Record status and architecture state are separate fields with separate vocabularies.
- [ ] Every status value has a transition rule and an owner entitled to apply it.
- [ ] Every artefact has a named accountable owner, and unowned artefacts are escalated.
- [ ] Decision records state context, decision, status and consequences, and later extensions are not attributed to the original pattern.
- [ ] Superseded decisions are retained and linked to their replacements.
- [ ] Every cited source has a note recording version, access date and the claims it supports.
- [ ] At least one traceability chain runs end to end, with gaps recorded explicitly.
- [ ] Checks can fail the build and cover links, terminology, structure and register consistency.
- [ ] Published exports are reproducible from source, and drift between them fails the build.
- [ ] Retired artefacts carry a terminal status, a mark on the artefact and removal from current views.

## References and further reading

- [NYGARD-ADR-2011] Michael Nygard, *Documenting Architecture Decisions*, 15 November 2011. Supports the five original ADR sections, the status values and the non-reuse rule. Informative.
- [MADR-4.0.0] ADR GitHub organisation, *MADR, Markdown Any Decision Records*, version 4.0.0, 17 September 2024. Supports identifying drivers, options and confirmation as later extensions. Informative.
- [IETF-RFC-2026] S. Bradner, *The Internet Standards Process, Revision 3*, RFC 2026 and BCP 9, October 1996. Supports `Historic` status instead of deletion. Normative in the IETF process, informative here.
- [ISO-42010] ISO/IEC/IEEE, *Software, systems and enterprise, Architecture description*, 2022. Supports architecture description, view and correspondence vocabulary. Normative for that vocabulary.
- [ISO-IEC-IEEE-29148-2018] ISO, IEC and IEEE, *Requirements engineering*, edition 2, 2018. Supports the requirement-to-evidence link. Normative for requirements information items.
- [DAMA-DMBOK2-2017] DAMA International, *DAMA-DMBOK*, second edition, 2017. Supports metadata needing its own owner and maintenance cycle. Informative.
- [BCBS-239] Basel Committee on Banking Supervision, *Principles for effective risk data aggregation and risk reporting*, 9 January 2013. Supports the banking motivation for lineage. Normative in its supervisory context.
- [OPEN-GROUP-ARCHIMATE-4] The Open Group, *ArchiMate 4 Specification*, 2026. Supports recording a language's edition in the register. Normative for ArchiMate concepts.
- [BIAN-SERVICE-LANDSCAPE-14] BIAN, *BIAN Service Landscape*, version 14.0, February 2026. Supports version pinning for candidate mappings. Normative for BIAN at that version.
- [IIA-THREE-LINES-CURRENT] The Institute of Internal Auditors, *Three Lines Model*, current statement. Supports separating doing, overseeing and assuring. Informative.
- [W3C-WCAG-2.2] W3C Web Accessibility Initiative, *Web Content Accessibility Guidelines 2.2*, 5 October 2023. Supports accessibility as a checked property of exports. Normative for accessibility criteria.
- [OMG-BPMN] Object Management Group, *Business Process Model and Notation*, 2.0.2, January 2014. Supports storing process models as interchange XML. Normative for BPMN.
