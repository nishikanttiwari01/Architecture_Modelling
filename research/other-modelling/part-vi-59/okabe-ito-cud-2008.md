# Source Note: OKABE-ITO-CUD-2008

## Bibliographic details

- Organisation or author: Masataka Okabe (Jikei Medical School) and Kei Ito (University of Tokyo)
- Title: Color Universal Design (CUD): How to make figures and presentations that are friendly to Colorblind people
- Version: Page dated 11.20.2002, modified on 2.15.2008 and 9.24.2008
- Publication date: 2002-11-20, with modifications in 2008
- Access date: 2026-08-06
- URL or identifier: https://jfly.uni-koeln.de/color/
- Source type: Recognised specialist practitioner guidance from research scientists who are themselves protanopes

## Supported claims

- Claim: Red-green colour vision deficiency affects roughly one in twelve Caucasian males (8 per cent), one in twenty Asian males (5 per cent) and one in twenty-five African males (4 per cent).
- Intended chapter(s): Chapter 59, Diagram Quality Guidelines.
- Normative or interpretive: Informative. These are the authors' reported population figures, offered as design motivation rather than as an epidemiological standard.

- Claim: A figure should combine colour with different shapes, positions and patterns rather than relying on colour differences alone.
- Intended chapter(s): Chapter 59.
- Normative or interpretive: Informative design guidance. It agrees with the normative requirement in `W3C-WCAG-2.2` Success Criterion 1.4.1, but it is not itself a standard.

- Claim: Where readers are expected to refer to elements by colour, the colour name should be stated explicitly in the text or legend.
- Intended chapter(s): Chapter 59.
- Normative or interpretive: Informative. This supports the book's rule that a legend must name the semantic role in words, not only show a swatch.

- Claim: A barrier-free palette avoids pure red in favour of vermilion, avoids yellow-green pairings, and alternates warm and cool hues when several categories must be distinguished.
- Intended chapter(s): Chapter 59.
- Normative or interpretive: Informative author-recommended palette construction.

## Relevant summary

Okabe and Ito set out Color Universal Design, a short set of rules for making scientific figures and presentations readable by people with all common types of colour vision. Both authors are protanopes, so the guidance is written from direct experience of the failure it prevents.

Three recommendations carry the argument. First, choose a colour scheme that people with any type of colour vision can distinguish. Second, do not depend on colour alone: vary shape, position and pattern as well. Third, state colour names explicitly where readers will use colour names to talk about the figure.

The proposed barrier-free palette replaces saturated red with vermilion and combines orange, yellow, bluish green, blue and reddish purple, alternating warm and cool hues so that adjacent categories differ in more than hue alone. The page gives the palette as swatches; Chapter 59 does not reproduce the specific values.

For Chapter 59, this source explains the mechanism behind the book's redundancy rule. The Part V palette in `diagrams/styles/part-v-palette.md` already requires a non-colour cue for every semantic role. Okabe and Ito supply the reason: for a red-green deficient reader, saturated red, orange, brown and mid green converge, so an amber control box and a red exception box can read as the same warm tint.

## Terminology and version notes

Use source key `[OKABE-ITO-CUD-2008]`.

The page uses "colorblind" and American spelling. Chapter 59 uses "colour vision deficiency" throughout, matching the book's British-English rule. The page carries no formal version number; cite it by its stated modification dates. Recheck the modification dates before final publication.

Do not present this source as a standard. Where a normative requirement is needed, cite `W3C-WCAG-2.2`.

## Copyright or reuse notes

Paraphrase. Do not reproduce the palette swatch image or the simulated-vision figures. Chapter 59 uses only the reported prevalence figures and the three stated design recommendations, both attributed.

## Verification status

Checked
