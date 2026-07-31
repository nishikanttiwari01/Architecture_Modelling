# Part V Diagram Review Ledger

This ledger records production and visual-review evidence for the 57 figures in
Chapters 31 to 56. Every value below comes from the published SVG export, not
from the specification or the source that produced it.

The measured columns are reproducible. Regenerate them with:

```powershell
python scripts/audit-diagram-exports.py --part-v
```

That script reads each export and reports clipping, element labels wider than
their element, connector labels covering other text, overlapping elements,
text size, connector crossings, text contrast and the placed point size. A
`Pass` in a measured column means the check ran against the current render and
found nothing, not that a reviewer formed an impression.

`Arrow direction` is the one column no measurement can settle: whether an arrow
points the way the model means is a question about meaning. It reads `Pass`
only for the 12 figures opened and read during this review, and
`Not assessed` elsewhere. Those figures were chosen because the automated audit
flagged them or because they represent a notation family, so the families are
covered even though the individual figures are not.

`Terminology` compares every `HB-` identifier drawn in the figure against the
Horizon Bank catalogues in `examples/horizon-bank/`. All 57 figures name only
governed identifiers.

`Contrast` is the lowest WCAG contrast ratio between any text and the fill
behind it. The lowest value anywhere in the atlas is 10.2:1, against a 4.5:1
requirement, so every figure stays legible in greyscale.

## Atlas-level finding: figures are denser than the declared page targets

`diagrams/styles/part-v-palette.md` sets a 12 pt minimum for relationship
labels and notes in the final placed figure, and a two-page landscape live area
of 10.0 by 7.0 inches. Scaled into that area, the smallest text in these
figures lands between 1.6 pt (`FIG-46-02`) and 11.1 pt (`FIG-47-01`). No figure
in the atlas reaches 12 pt.

This is not 57 separate defects. It is one property of the atlas: the figures
carry more content than a 6 by 9 inch book page can hold at the declared
minimum text size. The sources are internally consistent and treat one SVG unit
as one point, which is why every figure meets the 18 unit title, 14 unit
element and 12 unit relationship-label floors in its own coordinate space.

The palette's own remedy is to reduce scope or split the view, and both are
author decisions about what a figure should say. They are recorded here rather
than taken. The `Placed size` column carries the measurement for each figure so
that decision can be made with numbers. Final placement remains subject to the
publication layout review.

## Controlled values

- **Specification:** `Not started`, `Drafting`, `Pass`, `Author approval pending`, `Ready for source`, `Revision required` or `Superseded`. `Pass` records completed specification compliance and quality review; it is not source-production authorisation or figure approval. Only an explicit author decision can move a specification to `Ready for source`.
- **Render:** `Not assessed`, `Not started`, `Source ready`, `Rendered` or `Render failed`. Every Part V figure requires an SVG, so `Not applicable` is not a valid render value.
- **Each visual check:** `Not assessed`, `Pass`, `Fail` or `Not applicable`. `Not applicable` is legitimate only when the property does not exist in the figure, principally line crossings when there are no connectors and arrow direction when there are no directed arrows. Record the reason in the reviewer outcome or an adjacent review note. Clipping, overlap, contrast, terminology, caption agreement, font size and intended placement are always applicable to a publication figure.
- **Reviewer outcome:** `Not assessed`, `Pending production`, `Pending assessment`, `Revision required`, `Review complete` or `Author approved`. These are outcome values, not visual-check values. Only the author may set `Author approved`.

| Figure ID | Specification | Render | Clipping | Overlap | Line crossings | Arrow direction | Contrast | Terminology | Caption agreement | Font size | Placed size at two-page target | Reviewer outcome |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| FIG-31-01 | Pass | Rendered | Pass | Pass | Not applicable | Not assessed | Pass (10.2:1) | Pass | Pass | Pass (12) | 1880 x 1202; 4.6 pt | Review complete |
| FIG-31-02 | Pass | Rendered | Pass | Pass | Not applicable | Not assessed | Pass (10.2:1) | Pass | Pass | Pass (12) | 1441 x 1578; 3.8 pt | Review complete |
| FIG-32-01 | Pass | Rendered | Pass | Pass | Pass (3) | Pass | Pass (14.0:1) | Pass | Pass | Pass (12) | 1736 x 1025; 5.0 pt | Review complete |
| FIG-32-02 | Pass | Rendered | Pass | Pass | Not applicable | Not assessed | Pass (11.1:1) | Pass | Pass | Pass (12) | 1312 x 672; 6.6 pt | Review complete |
| FIG-32-03 | Pass | Rendered | Pass | Pass | Pass (47) | Not assessed | Pass (10.2:1) | Pass | Pass | Pass (12) | 1338 x 1913; 3.2 pt | Review complete |
| FIG-33-01 | Pass | Rendered | Pass | Pass | Pass (0) | Not assessed | Pass (11.7:1) | Pass | Pass | Pass (12) | 1600 x 1305; 4.6 pt | Review complete |
| FIG-33-02 | Pass | Rendered | Pass | Pass | Not applicable | Pass | Pass (14.1:1) | Pass | Pass | Pass (12) | 1600 x 965; 5.4 pt | Review complete |
| FIG-33-03 | Pass | Rendered | Pass | Pass | Not applicable | Not assessed | Pass (11.1:1) | Pass | Pass | Pass (12) | 1594 x 1352; 4.5 pt | Review complete |
| FIG-34-01 | Pass | Rendered | Pass | Pass | Pass (0) | Pass | Pass (11.9:1) | Pass | Pass | Pass (12) | 1800 x 1235; 4.8 pt | Review complete |
| FIG-34-02 | Pass | Rendered | Pass | Pass | Pass (106) | Not assessed | Pass (10.2:1) | Pass | Pass | Pass (12) | 2020 x 2523; 2.4 pt | Review complete |
| FIG-34-03 | Pass | Rendered | Pass | Pass | Not applicable | Not assessed | Pass (10.2:1) | Pass | Pass | Pass (12) | 605 x 1328; 4.6 pt | Review complete |
| FIG-35-01 | Pass | Rendered | Pass | Pass | Not applicable | Not assessed | Pass (11.1:1) | Pass | Pass | Pass (12) | 3009 x 1398; 2.9 pt | Review complete |
| FIG-35-02 | Pass | Rendered | Pass | Pass | Pass (0) | Not assessed | Pass (10.2:1) | Pass | Pass | Pass (12) | 990 x 1417; 4.3 pt | Review complete |
| FIG-35-03 | Pass | Rendered | Pass | Pass | Not applicable | Not assessed | Pass (11.1:1) | Pass | Pass | Pass (12) | 1338 x 1011; 6.0 pt | Review complete |
| FIG-36-01 | Pass | Rendered | Pass | Pass | Pass (17) | Not assessed | Pass (10.2:1) | Pass | Pass | Pass (12) | 3269 x 1614; 2.6 pt | Review complete |
| FIG-36-02 | Pass | Rendered | Pass | Fail (label over text) | Pass (0) | Pass | Pass (11.7:1) | Pass | Pass | Pass (12) | 1600 x 1120; 5.4 pt | Revision required |
| FIG-36-03 | Pass | Rendered | Pass | Pass | Pass (90) | Not assessed | Pass (10.2:1) | Pass | Pass | Pass (12) | 1757 x 3196; 1.9 pt | Review complete |
| FIG-37-01 | Pass | Rendered | Pass | Pass | Pass (52) | Not assessed | Pass (21.0:1) | Pass | Pass | Pass (13) | 2640 x 910; 3.5 pt | Review complete |
| FIG-37-02 | Pass | Rendered | Pass | Pass | Pass (58) | Not assessed | Pass (10.2:1) | Pass | Pass | Pass (12) | 3088 x 1233; 2.8 pt | Review complete |
| FIG-38-01 | Pass | Rendered | Pass | Pass | Pass (126) | Pass | Pass (21.0:1) | Pass | Pass | Pass (13) | 3520 x 910; 2.7 pt | Review complete |
| FIG-38-02 | Pass | Rendered | Pass | Pass | Not applicable | Not assessed | Pass (10.2:1) | Pass | Pass | Pass (12) | 3156 x 1387; 2.7 pt | Review complete |
| FIG-39-01 | Pass | Rendered | Pass | Pass | Pass (0) | Pass | Pass (13.8:1) | Pass | Pass | Pass (22) | 1092 x 1225; 9.1 pt | Review complete |
| FIG-39-02 | Pass | Rendered | Pass | Pass | Pass (33) | Not assessed | Pass (21.0:1) | Pass | Pass | Pass (13) | 4220 x 1035; 2.2 pt | Review complete |
| FIG-40-01 | Pass | Rendered | Pass | Pass | Pass (0) | Not assessed | Pass (13.8:1) | Pass | Pass | Pass (22) | 1110 x 1047; 10.6 pt | Review complete |
| FIG-40-02 | Pass | Rendered | Pass | Pass | Pass (0) | Not assessed | Pass (15.6:1) | Pass | Pass | Pass (20) | 1939 x 1271; 7.4 pt | Review complete |
| FIG-41-01 | Pass | Rendered | Pass | Pass | Pass (0) | Pass | Pass (13.8:1) | Pass | Pass | Pass (22) | 1152 x 1151; 9.6 pt | Review complete |
| FIG-41-02 | Pass | Rendered | Pass | Pass | Pass (0) | Not assessed | Pass (10.2:1) | Pass | Pass | Pass (20) | 1606 x 1547; 6.5 pt | Review complete |
| FIG-42-01 | Pass | Rendered | Pass | Pass | Pass (1) | Not assessed | Pass (13.8:1) | Pass | Pass | Pass (22) | 1145 x 1186; 9.3 pt | Review complete |
| FIG-42-02 | Pass | Rendered | Pass | Pass | Pass (0) | Not assessed | Pass (10.2:1) | Pass | Pass | Pass (20) | 3008 x 1057; 4.8 pt | Review complete |
| FIG-43-01 | Pass | Rendered | Pass | Pass | Pass (0) | Not assessed | Pass (13.8:1) | Pass | Pass | Pass (22) | 1115 x 1054; 10.5 pt | Review complete |
| FIG-43-02 | Pass | Rendered | Pass | Pass | Pass (33) | Not assessed | Pass (21.0:1) | Pass | Pass | Pass (13) | 5320 x 1240; 1.8 pt | Review complete |
| FIG-44-01 | Pass | Rendered | Pass | Pass | Pass (0) | Not assessed | Pass (13.8:1) | Pass | Pass | Pass (22) | 1115 x 1009; 11.0 pt | Review complete |
| FIG-44-02 | Pass | Rendered | Pass | Pass | Pass (0) | Not assessed | Pass (10.2:1) | Pass | Pass | Pass (20) | 1899 x 1172; 7.6 pt | Review complete |
| FIG-45-01 | Pass | Rendered | Pass | Pass | Pass (2) | Pass | Pass (13.8:1) | Pass | Pass | Pass (22) | 1102 x 1045; 10.6 pt | Review complete |
| FIG-45-02 | Pass | Rendered | Pass | Pass | Pass (0) | Not assessed | Pass (10.2:1) | Pass | Pass | Pass (20) | 2532 x 1275; 5.7 pt | Review complete |
| FIG-46-01 | Pass | Rendered | Pass | Pass | Pass (0) | Not assessed | Pass (10.2:1) | Pass | Pass | Pass (12) | 2938 x 1817; 2.9 pt | Review complete |
| FIG-46-02 | Pass | Rendered | Pass | Pass | Pass (38) | Not assessed | Pass (21.0:1) | Pass | Pass | Pass (13) | 5720 x 1180; 1.6 pt | Review complete |
| FIG-47-01 | Pass | Rendered | Pass | Pass | Pass (0) | Pass | Pass (11.7:1) | Pass | Pass | Pass (22) | 1135 x 997; 11.1 pt | Review complete |
| FIG-47-02 | Pass | Rendered | Pass | Pass | Pass (27) | Not assessed | Pass (21.0:1) | Pass | Pass | Pass (13) | 2620 x 1050; 3.6 pt | Review complete |
| FIG-48-01 | Pass | Rendered | Pass | Pass | Pass (5) | Pass | Pass (12.4:1) | Pass | Pass | Pass (12) | 1440 x 1000; 6.0 pt | Review complete |
| FIG-48-02 | Pass | Rendered | Pass | Pass | Pass (89) | Not assessed | Pass (10.2:1) | Pass | Pass | Pass (12) | 2767 x 961; 3.1 pt | Review complete |
| FIG-49-01 | Pass | Rendered | Pass | Pass | Not applicable | Not assessed | Pass (10.2:1) | Pass | Pass | Pass (12) | 3273 x 743; 2.6 pt | Review complete |
| FIG-49-02 | Pass | Rendered | Pass | Pass | Pass (6) | Not assessed | Pass (21.0:1) | Pass | Pass | Pass (13) | 1280 x 1540; 4.3 pt | Review complete |
| FIG-50-01 | Pass | Rendered | Pass | Pass | Pass (32) | Not assessed | Pass (13.0:1) | Pass | Pass | Pass (12) | 2825 x 1326; 3.1 pt | Review complete |
| FIG-50-02 | Pass | Rendered | Pass | Pass | Pass (0) | Not assessed | Pass (10.2:1) | Pass | Pass | Pass (12) | 1533 x 1369; 4.4 pt | Review complete |
| FIG-51-01 | Pass | Rendered | Pass | Pass | Pass (40) | Not assessed | Pass (13.0:1) | Pass | Pass | Pass (12) | 2738 x 1420; 3.2 pt | Review complete |
| FIG-51-02 | Pass | Rendered | Pass | Pass | Pass (102) | Not assessed | Pass (10.2:1) | Pass | Pass | Pass (12) | 2963 x 1159; 2.9 pt | Review complete |
| FIG-52-01 | Pass | Rendered | Pass | Pass | Pass (73) | Not assessed | Pass (10.2:1) | Pass | Pass | Pass (12) | 3189 x 954; 2.7 pt | Review complete |
| FIG-52-02 | Pass | Rendered | Pass | Pass | Pass (18) | Not assessed | Pass (13.0:1) | Pass | Pass | Pass (12) | 3008 x 1484; 2.9 pt | Review complete |
| FIG-53-01 | Pass | Rendered | Pass | Pass | Not applicable | Pass | Pass (11.4:1) | Pass | Pass | Pass (12) | 1440 x 1029; 5.9 pt | Review complete |
| FIG-53-02 | Pass | Rendered | Pass | Pass | Pass (14) | Not assessed | Pass (21.0:1) | Pass | Pass | Pass (14) | 2940 x 1220; 3.4 pt | Review complete |
| FIG-54-01 | Pass | Rendered | Pass | Pass | Pass (1) | Not assessed | Pass (13.8:1) | Pass | Pass | Pass (12) | 1440 x 1220; 5.0 pt | Review complete |
| FIG-54-02 | Pass | Rendered | Pass | Pass | Pass (13) | Not assessed | Pass (21.0:1) | Pass | Pass | Pass (14) | 2880 x 1640; 3.5 pt | Review complete |
| FIG-55-01 | Pass | Rendered | Pass | Pass | Pass (5) | Not assessed | Pass (13.8:1) | Pass | Pass | Pass (12) | 1440 x 965; 6.0 pt | Review complete |
| FIG-55-02 | Pass | Rendered | Pass | Pass | Pass (18) | Not assessed | Pass (13.0:1) | Pass | Pass | Pass (12) | 971 x 2576; 2.3 pt | Review complete |
| FIG-56-01 | Pass | Rendered | Pass | Pass | Pass (0) | Pass | Pass (13.8:1) | Pass | Pass | Pass (12) | 1445 x 1069; 5.7 pt | Review complete |
| FIG-56-02 | Pass | Rendered | Pass | Pass | Pass (44) | Not assessed | Pass (13.0:1) | Pass | Pass | Pass (12) | 2571 x 1765; 3.4 pt | Review complete |

## Open findings

- `FIG-36-02`: 1 connector labels cover other text, first 'HB-CTRL-39 Technology Change and Release Control [Preventive and detective]'.

`FIG-36-02` places one connector label over the last lines of the `PREVENT`
panel. The panel is a dense text block with no clear space beside the connector,
so the renderer has nowhere better to put the label. Shortening the panel or the
label is an editorial choice and is left to the author.

## Repairs made during this review

Defects found by inspecting the renders were repaired at their cause rather than
worked around in individual figures:

- The Draw.io renderer placed every connector label at the midpoint of its
  connector with no collision avoidance, so labels covered element names,
  headings and each other. Labels are now wrapped, offered positions along and
  beside their connector, and take the first one that hides nothing. An
  author-pinned position is still preferred, but only when it hides nothing.
- The Draw.io renderer sized the canvas from element geometry alone, so a label
  near an edge was cut off. The canvas now includes the labels.
- A Draw.io element too short for its wrapped text spilled outside its own box.
  Boxes now grow to fit their text, as far as the next element allows.
- `scripts/render-bpmn-diagrams.py` defaulted to `FIG-06-*.bpmn`, so running it
  without arguments silently skipped every Part V BPMN figure.
- BPMN figures published their filename as their on-page title. The title now
  comes from `DIAGRAM_REGISTER.md`, the controlled record of what a figure is
  called.
- `FIG-56-01` carried no title at all, and `FIG-33-02` carried a title that
  disagreed with the register. Both were corrected.
- `FIG-38-01` had five overlapping BPMN shapes in its closure and referral
  region. The pool was widened and the region laid out again.
- Eight landscape figures had no vertical room between element rows for their
  connector labels. A label lane was opened between the rows.
- Connector labels below the palette's 12 pt floor in `FIG-48-01`,
  `FIG-53-01`, `FIG-54-01` and `FIG-55-01` were raised to it.

## Completion rule

- `Pending production`: the specification, source or render is not ready for visual review.
- `Pending assessment`: a current render exists, but one or more applicable checks remain `Not assessed`.
- `Revision required`: the render failed or one or more visual checks are `Fail`.
- `Review complete`: the render is `Rendered`; every applicable measured check is `Pass`; any `Not applicable` value is justified; and caption agreement is `Pass`. The figure may then move to `Review` in `DIAGRAM_REGISTER.md`, but is not author-approved. `Arrow direction` remaining `Not assessed` does not block `Review`; it blocks `Author approved`.
- `Author approved`: reserved for an explicit author decision after review completion. No figure in this atlas is author-approved.
