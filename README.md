# HLTH-20245: Pure Lean 4 Formal Resolution of HLTH-20245: Common Mucosal Vaccination Strategy for Tuberculosis and Pertussis

[![Verify Lean 4](https://github.com/sntntHb/hlth-20245-tb-pertussis-vaccination-lean4/actions/workflows/verify-lean4.yml/badge.svg)](https://github.com/sntntHb/hlth-20245-tb-pertussis-vaccination-lean4/actions/workflows/verify-lean4.yml)

Machine-checked, standalone **Lean 4** (`leanprover/lean4:v4.36.0`, zero external dependencies, `Init`-only) formalization addressing **HLTH-20245** (Camille Locht, *"A common vaccination strategy to solve unsolved problems of tuberculosis and pertussis?"*, *Microbes and Infection*, 2008, `doi:10.1016/j.micinf.2008.07.008`).

## Verification
```bash
lean -o TBPertussisVaccinationResolution.olean TBPertussisVaccinationResolution.lean
python3 verify_all.py
```
