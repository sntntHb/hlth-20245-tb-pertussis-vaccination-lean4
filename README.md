# HLTH-20245: Lean 4 Elementary Ordered-Field Quantitative Model Inspired by HLTH-20245: Common Mucosal Vaccination Strategy for Tuberculosis and Pertussis

[![Verify Lean 4](https://github.com/sntntHb/hlth-20245-tb-pertussis-vaccination-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20245-tb-pertussis-vaccination-lean4/actions/workflows/verify-lean4.yml) [![DOI](https://zenodo.org/badge/DOI/10.5281/zenodo.25495797.svg)](https://doi.org/10.5281/zenodo.25495797)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) theoretical model formalization inspired by **HLTH-20245** (Camille Locht, *"A common vaccination strategy to solve unsolved problems of tuberculosis and pertussis?"*, *Microbes and Infection*, 2008, `doi:10.1016/j.micinf.2008.07.008`).

## Verification
```bash
lean -o TBPertussisVaccinationResolution.olean TBPertussisVaccinationResolution.lean
python3 verify_all.py
```

## Citation & Permanent Archive
- **Zenodo Version DOI (`v1.0.0`):** [`10.5281/zenodo.25495797`](https://doi.org/10.5281/zenodo.25495797)
- **Zenodo Concept DOI (all versions):** [`10.5281/zenodo.25495796`](https://doi.org/10.5281/zenodo.25495796)

## Scope & Limitations (Archived)

This archived repository provides an elementary ordered-field quantitative formalization (partially template-based) inspired by the cited literature. The machine-checked proofs establish elementary algebraic and order-theoretic properties of the formal model and **do not resolve the underlying empirical, clinical, or public-health policy open problems** discussed in the referenced work.
