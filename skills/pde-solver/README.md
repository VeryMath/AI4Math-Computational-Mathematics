# pde-solver

[中文](README.zh-CN.md) · [Agent instructions](SKILL.md)

> Solve −Δu=2π²sin(πx)sin(πy) on the unit square with boundary values x+y.

The solution x+y+sin(πx)sin(πy) has nonzero boundary data. NumPy and SciPy should give a maximum error decreasing by about four per refinement. Also check the zero-source affine solution to catch omitted boundary contributions.

Run from this package in a full checkout.

```bash
python3 scripts/poisson.py
```

## Errors in a time-dependent problem

> At x=1/2 and T=0.1, separate the errors for uₜ=κuₓₓ with zero boundary values on [0,1] and initial state sin(πx).

Use Python 3.10+, NumPy, SciPy and mpmath 1.2+. The first command varies one input at a time. The second sets 16 intervals, 40 backward Euler steps and 96 Jacobi sweeps per step, then changes the target diffusivity 1 to 1.01.

```bash
python3 scripts/heat_budget.py
python3 scripts/heat_budget.py --case 16 40 96 --diffusivity 101/100
```

| Change at κ=1 | Comparison at the center | Approximate values |
| --- | --- | --- |
| 8, 16, 32 intervals | Spatial evolution against the continuum | 0.004733, 0.001182, 0.0002955 |
| 20, 40, 80 steps with n=16 | Time scheme against the spatial evolution | 0.008864, 0.004477, 0.002250 |
| 1, 4, 16 sweeps with n=16 and 40 steps | Iteration against an exact discrete step at every time | 0.26965, 0.03577, 0.00002657 |

The isolated orders approach two in space and one in time. At 96 sweeps, n=16 and 40 steps, the binary32 and binary64 discrepancies from the same finite-iteration formula are about 3×10⁻⁷ and 3×10⁻¹⁵ on the test machine. The direct banded solve checks the time scheme separately. These finite-precision comparisons depend on the platform.

Changing κ to 1.01 changes the continuous center value by about −0.0036604. The spatial and temporal errors have opposite sign to that change, and the total signed error is about +0.0020441. This measures sensitivity to a model change. Physical model error remains unknown. See [the derivation and residual definition](references/heat.md).
