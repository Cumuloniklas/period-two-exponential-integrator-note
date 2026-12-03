# A period-two counterexample for a state-dependent exponential integrator

**Displayed author:** Anonymous  
**Status:** Unrefereed technical note, Version 0.1. No publication or external review is claimed; no DOI is assigned to this draft.



## Summary

This note gives an analytically certified two-state example for the first-order update `y[n+1] = exp(h A(y[n])) y[n]`. The continuous system has a unique globally asymptotically stable equilibrium, while the discrete map has a nontrivial period-two orbit at `lambda*h = log(10)`. The update still preserves positivity and total mass. The result concerns only the state-dependent reading of the first-order method; it does not address the cited paper as a whole or its higher-order methods.

The orbit's existence is proved by rational sign bounds and the intermediate value theorem. The numerical values in the paper are illustrations only.

## Limitations

- The example is a constructed two-state system; application-scale relevance is not evaluated.
- The counterexample concerns only the first-order state-dependent step at the specified dimensionless step size.
- A possible narrower interpretation for constant `A` is not contradicted.
- No novelty, external validation, peer review, or publication readiness is claimed.
- The small-step contraction bound applies only to the fixed rate function in `Proof.pdf` and is sufficient, not necessary.

## Project structure
- `src/nachweis.py`: unchanged copy of the existing standard-library verification script.
- `results/nachweis_ausgabe.txt`: focused run output for the packaged script.
- `LICENSE-CODE.md` and `LICENSE-TEXT.md`: proposed licenses, not yet adopted.
- `CITATION.cff`: draft metadata only; no DOI or repository URL is assigned.



## AI assistance

AI-assisted tools were used to support literature organization, programming and drafting. Human verification of the cited sources, mathematical arguments, code and numerical results remains pending; this version is an unrefereed working draft.
