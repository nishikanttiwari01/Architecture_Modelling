---
task_id: "CH-12-security-modelling"
file: "manuscript/part-02-modelling-languages/12-security-modelling.md"
part: "II"
phase: 2
current_words: 7223
target_words: 6800
grade: "C+"
passes: "Pass A, Pass B, Pass C, Rule 3, Rule 4, Rule 10"
claimed_by: ""
claimed_at: ""
status: "open"
---

# CH-12-security-modelling: Security Modelling

**File:** `manuscript/part-02-modelling-languages/12-security-modelling.md`
**Now:** 7223 words, grade C+. **Target:** 6800 words.
**Run:** Pass A, Pass B, Pass C, Rule 3, Rule 4, Rule 10
**Part's exclusive job:** Teach the notation. Symbols, glyphs, arrowheads, markers, and how to draw one from a blank page.

## Verdict from the review

Strong on traceability and governance, weak on all three techniques named in its own reader outcomes.

The best structural idea in Part II is here: the threat-to-control-to-evidence trace (`asset -> security objective -> threat scenario -> vulnerability -> impact and likelihood -> control -> evidence -> residual risk`), executed in an eight-row control map, with threat IDs T12-01 to T12-08 carried consistently into the DFD and the attack tree. **Nothing else in the book demonstrates cross-artefact traceability this well.** Advertise it as the chapter's method.

But:

**STRIDE is correct as a list and incomplete as a method.** STRIDE-per-element is how STRIDE is actually applied: external entity gets S and R; process gets all six; data store gets T, R, I, D; data flow gets T, I, D. Without that mapping the reader has a mnemonic and no procedure. The chapter half-senses this at line 236 and never supplies the missing half. Note that the chapter's own cited source, the OWASP threat modelling material, contains STRIDE-per-element. **Losing to your own citation is a problem.**

**Attack trees take only AND/OR from Schneier.** The cited 1999 article is substantially about assigning values to leaf nodes (cost, feasibility, special equipment, legality) and propagating them up so you can compare paths. Line 245 says attack trees are useful "when the team can compare paths" and never explains the mechanism. That is the citation's main contribution, dropped.

**Zero trust gets one sentence** plus a PDP/PEP definition. No tenets, no policy engine / policy administrator / PEP components, no microsegmentation, and no answer to the actual modelling question: how does a ZTA diagram differ from a perimeter diagram?

**Privacy modelling has no method.** LINDDUN, the privacy counterpart to STRIDE and the obvious thing to teach in a chapter that teaches STRIDE, is absent from the whole manuscript.

`[OWASP-ASVS-5.0.0]` is cited and never used.

## What to fix

1. **Add STRIDE-per-element** as a table and apply it to the chapter's own DFD.
2. **Add leaf-node valuation to the attack tree section** and rework the existing tree so paths can actually be compared.
3. **Add LINDDUN** and a privacy threat pass over the same DFD, so the reader sees the two methods on one artefact.
4. **Expand zero trust** to a short section: tenets, logical components, microsegmentation, and how the diagram changes.
5. **Add a worked threat-modelling session procedure.** The chapter describes the outputs of threat modelling without teaching the activity. One hour, on the chapter's own DFD: decompose, enumerate per element, rank, mitigate, review.
6. **Attribute Shostack's four questions** and give the fourth ('Did we do a good job?') its force. It is the step teams skip.
7. **Add** a risk-ranking method or an argued reason not to use one; MITRE ATT&CK named; supply chain and SBOM (a 2026 security modelling chapter without a word on software supply chain is a notable gap); secrets and key management as modelling concerns; how threat models are kept current as architecture changes.
8. **Use `[OWASP-ASVS-5.0.0]` in the body or remove it.**
9. **Rule 4:** figure numbering has a gap (12-01, 12-02, 12-04, 12-05) because FIG-12-03 was cancelled. Renumber contiguously.
10. **Delete the cancellation history.** Line 35 and line 180 both document that TABLE-12-01 'replaces the retired planned figure FIG-12-03'. No reader has any use for either sentence.
11. **Stop re-teaching DFDs.** Chapter 8 owns DFD notation. Keep the security-specific application (trust boundaries) and cross-reference the rest.
12. **Twelve ordinal mistakes**, the longest such list in the book. By item eight the form has collapsed. Apply Rule 7.
13. **Nineteen-item review checklist** including a figure status field from a tracking system. Rule 5.
14. Ten `answers:` openers. Four `Accessibility text:` plus four `Limitation:` paragraphs interleaved with prose (Rule 10). One use of 'you' in 7,223 words.
15. Rule 12: first-person passage. Hook: a control that existed on the diagram and not in production.

## Definition of done

- [ ] STRIDE-per-element, leaf-node valuation and LINDDUN are all present and applied to the chapter's own DFD.
- [ ] A worked session procedure exists.
- [ ] Supply chain and SBOM have a position.
- [ ] Figures are contiguous; cancellation history is gone.
- [ ] Review checklist at 8 items or fewer.
- [ ] ASVS is used or removed.

## Do not

- **Do not touch the T12-01 to T12-08 traceability discipline or the control map.** They are the chapter's contribution and the model for the rest of the book.
- Do not cut the three-way authorisation disambiguation (access authorisation, business approval, payment-provider authorisation). It is cleanly made and rare.
