# numerical-linear-algebra

[中文](README.zh-CN.md) · [Agent instructions](SKILL.md)

> Measure the sensitivity of diag(1,10⁻¹⁰)x=(1,0) to a change of 10⁻¹⁰ in the second component of the right side.

NumPy gives a condition number of 10¹⁰. A tiny residual coexists with a change of one in the solution. A relative cutoff of 10⁻⁸ instead retains one direction. The exact singular example checks the minimum norm solution.

Run from this package in a full checkout.

```bash
python3 scripts/diagnose.py
```
