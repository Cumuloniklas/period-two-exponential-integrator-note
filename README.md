# A period-two counterexample for a state-dependent exponential integrator

**Displayed author:** Anonymous  
**Status:** Unrefereed technical note, Version 0.1. No publication or external review is claimed; no DOI is assigned to this draft.

`Anonymous` is a pseudonym, not a guarantee of complete anonymity.

## Summary

This note gives an analytically certified two-state example for the first-order update `y[n+1] = exp(h A(y[n])) y[n]`. The continuous system has a unique globally asymptotically stable equilibrium, while the discrete map has a nontrivial period-two orbit at `lambda*h = log(10)`. The update still preserves positivity and total mass. The result concerns only the state-dependent reading of the first-order method; it does not address the cited paper as a whole or its higher-order methods.

The orbit's existence is proved by rational sign bounds and the intermediate value theorem. The numerical values in the paper are illustrations only.

## Limitations

- The example is a constructed two-state system; application-scale relevance is not evaluated.
- The counterexample concerns only the first-order state-dependent step at the specified dimensionless step size.
- A possible narrower interpretation for constant `A` is not contradicted.
- No novelty, external validation, peer review, or publication readiness is claimed.
- The small-step contraction bound applies only to the fixed rate function in `main.tex` and is sufficient, not necessary.

## Project structure

- `main.tex`: manuscript source.
- `references.bib`: the single verified bibliographic entry used by the manuscript.
- `src/nachweis.py`: unchanged copy of the existing standard-library verification script.
- `results/nachweis_ausgabe.txt`: focused run output for the packaged script.
- `AI_DISCLOSURE_TODO.md`: required human checks before any publication decision.
- `LICENSE-CODE.md` and `LICENSE-TEXT.md`: proposed licenses, not yet adopted.
- `CITATION.cff` and `zenodo_metadata_draft.json`: draft metadata only; no DOI or repository URL is assigned.

The metadata files are drafts and have not been schema/API-validated. No release date, repository URL, or DOI is assigned; enter a date only during a later manual deposit and use a DOI only after Zenodo assigns it. Validate the metadata manually before any deposit.

## Build and reproduction

The project is intended for pdfLaTeX plus BibTeX and does not require shell escape. In Overleaf, select `main.tex` as the main document and use the default pdfLaTeX/BibTeX workflow.

To reproduce the focused numerical check with Python 3 (standard library only), run from this project directory:

```bash
python3 src/nachweis.py
```

The recorded output is in `results/nachweis_ausgabe.txt`. The script checks the scalar-map bracket, compares a Taylor evaluation of the matrix-exponential action against the scalar reduction, and localizes the already analytically proved orbit by bisection. Bisection is not the existence proof.

The packaged control run completed with exit status 0.

**Build status in the preparation environment:** no `pdflatex`, `latexmk`, or `bibtex` executable was available, so no PDF was generated here. Compilation and visual PDF review remain outstanding.

## Overleaf

Use **New Project → Upload Project** and upload this project folder as a ZIP. No images or files outside this folder are required.

## AI assistance

AI-assisted tools were used to support literature organization, programming and drafting. Human verification of the cited sources, mathematical arguments, code and numerical results remains pending; this version is an unrefereed working draft.

This disclosure reports tool use and pending verification; it is not an authorship or credit claim. Do not replace it with the final author-verified wording until the checklist in `AI_DISCLOSURE_TODO.md` has actually been completed.

## Identifiers

No repository URL or DOI is assigned to this draft.
