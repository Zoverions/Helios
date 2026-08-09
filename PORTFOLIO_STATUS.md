# Portfolio status and numerical-validation boundary

Evidence snapshot: `5bebe513940796eee2cbaed228b8648cfe6031e2` (2026-08-09 review)

## Current status

Helios is the canonical Resonant Entropy Field numerical toolkit. The snapshot contains a one-dimensional Fokker–Planck implementation, CLI entry points, tests, and a neuromorphic phase-diagram stub. The initial baseline failed during collection because the review environment had not installed declared dependencies. A follow-up isolated Python 3.12 editable install with the declared development extra passed 8 tests. That software result is not scientific validation.

No scientific, clinical, consciousness, alignment, or production claim is marked verified.

## Evidence levels

Every result must be labelled as one of:

- **unit check:** software behavior on a fixture;
- **analytical validation:** comparison with a declared closed-form solution;
- **numerical validation:** convergence/stability comparison with a declared reference method;
- **exploratory simulation:** output without external empirical validation;
- **experimental application:** domain-specific work requiring its own data and evaluation protocol.

The neuromorphic phase diagram remains a stub until it has a defined model, fixtures, convergence behavior, and benchmark. CLI execution or figure generation is not evidence that a physical theory is correct.

## Validation roadmap

1. Pin a reproducible Python environment and run the existing suite from a clean install.
2. Add conservation, normalization, boundary-condition, convergence, and stability checks for the Fokker–Planck solver.
3. Compare against analytical solutions and an established numerical implementation with declared tolerances.
4. Record units, parameter domains, random seeds, solver settings, and negative results.
5. Keep medical/EEG work under `applications/eeg-experimental/` with a visible nonclinical notice.
6. Require dataset licensing/provenance and patient-level train/test separation before any EEG predictive claim.
7. Accept material from `zgum` only after file-level license, provenance, duplication, and destination-test review.

The primary toolkit must remain numerical and reproducible; experimental applications do not inherit validation from the core.
