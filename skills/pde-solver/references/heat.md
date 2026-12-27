# Error accounting for one heat mode

Use uₜ=κuₓₓ on 0<x<1, zero endpoint values, u(x,0)=sin(πx), and T=1/10.
The target coefficient is 1. Vary κ only to compare mathematical models. The
reported quantity is the signed center value at T, with an even interval count n.
This example has no physical observations.

Let h=1/n, τ=T/m and μ=κτ/h². The negative centered difference operator has
eigenvalue λₕ=4 sin²(πh/2)/h² on the sampled initial vector. Its center entry
is exactly 1. Backward Euler solves a tridiagonal system with diagonal 1+2μ,
off-diagonals −μ and right side equal to the previous state. The modal gain
g=1/(1+κτλₕ) lies in (0,1), and every discrete mode is damped for τ>0.

Initialize Jacobi at the previous time state for every step. The error from
the exact step on this mode is multiplied on each sweep by
β=2μ cos(πh)/(1+2μ), with |β|<1. After j sweeps the modal gain is
q=g+(1−g)βʲ. This also describes subsequent steps because the single mode
is preserved in exact arithmetic. The implementation uses `log1p` and
`expm1` for qᵐ−gᵐ when the two powers nearly agree.

| Output | Signed difference at the center |
| --- | --- |
| model_change | exp(−κπ²T) − exp(−π²T) |
| space_error | exp(−κλₕT) − exp(−κπ²T) |
| time_error | gᵐ − exp(−κλₕT) |
| iteration_error | qᵐ − gᵐ |
| arithmetic_gap32 or arithmetic_gap64 | Computed center in the indicated precision minus qᵐ |

Adding the signed terms for one precision gives the computed center minus
the target. Their absolute values need not add to the observed error.
The analytic expressions use 60 decimal digits with mpmath and results are
reported as binary64 numbers. These are numerical comparisons without
outward rounding. The arithmetic gap includes the sampled initial state,
input conversion and the iteration arithmetic.

The program also evolves the full grid by SciPy's banded direct solve in
binary64 and compares the final center to gᵐ. The maximum step residual is
the largest absolute entry of A uⁱ−uⁱ⁻¹ over all steps, recomputed in
binary64 for each precision. It is a diagnostic for the discrete equation.
The two reported orders compare successive isolated spatial and temporal
terms. They need not describe the total error as only one resolution changes.
