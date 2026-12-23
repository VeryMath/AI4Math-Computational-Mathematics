# pde-solver

[中文](README.zh-CN.md) · [Agent instructions](SKILL.md)

> Solve −Δu=2π²sin(πx)sin(πy) on the unit square with boundary values x+y.

The solution x+y+sin(πx)sin(πy) has nonzero boundary data. NumPy and SciPy should give a maximum error decreasing by about four per refinement. Also check the zero-source affine solution to catch omitted boundary contributions.

Run from this package in a full checkout.

```bash
python3 scripts/poisson.py
```
