# numerical-linear-algebra

[中文](README.zh-CN.md) · [Agent instructions](SKILL.md)

> Measure the sensitivity of diag(1,10⁻¹⁰)x=(1,0) to a change of 10⁻¹⁰ in the second component of the right side.

NumPy gives a condition number of 10¹⁰. A tiny residual coexists with a change of one in the solution. A relative cutoff of 10⁻⁸ instead retains one direction. The exact singular example checks the minimum norm solution.

Run from this package in a full checkout.

```bash
python3 scripts/diagnose.py
```

## Data, arithmetic and iteration

> Compare the original equations with those stored in single and double precision. Keep the iteration error separate.

Take A with rows (1,1) and (1,1+δ), and b=(2,2+δ+η) with δ>0. Exact subtraction gives x=(1−η/δ,1+η/δ). The maximum change from η=0 is |η|/δ. Replacing A by the all-ones matrix while keeping b fixed gives a different model with minimum-norm least-squares solution ((2+b₂)/4,(2+b₂)/4). This is a sensitivity comparison. The original matrix is specified directly, so it has no mesh or time discretization error.

Use Python 3.10+ and NumPy. The first command varies δ, η and storage precision. The second focuses on loss of rank.

```bash
python3 scripts/perturbation.py
python3 scripts/perturbation.py --delta 1e-8 --eta 1e-8
```

| Setting | Evidence |
| --- | --- |
| δ=10⁻⁵, η=10⁻⁸ | The ideal solution shifts by 0.001. In binary32 the stored problem has exact solution (1,1). A zero stored residual can coexist with 0.001 error against the intended solution. |
| δ=η=10⁻⁸ | The ideal solution is (0,2). In binary32 the two rows coincide and the stored problem is nonunique. Binary64 retains both rows. A relative SVD cutoff 10⁻⁶ retains only one direction. |
| δ=0.1, η=0 | For binary64 inputs, the Jacobi iteration error drops from about 0.82645 after four sweeps to 0.0022432 after 128 sweeps. |

The script converts each stored value back to an exact fraction. It compares the exact solution of the stored problem to the intended one, then compares the direct solve to that stored reference. It recomputes the residual and the scaled backward error ‖r‖∞/(‖A‖∞‖x‖∞+‖b‖∞) from the stored fractions. The cutoff experiment runs separately in binary64 on the same stored data. Its solution gap includes the effect of numerical computation.

Jacobi starts from zero. After every two sweeps its exact error vector is divided by the stored bottom-right entry. At each checkpoint the script compares the rational iterate to the exact stored solution and the floating iterate to the rational iterate. All reported gaps use the infinity norm. The condition estimate uses the 2-norm. Norms of errors need not add to the total error.
