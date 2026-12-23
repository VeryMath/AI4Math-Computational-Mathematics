# algorithm-to-code

[中文](README.zh-CN.md) · [Agent instructions](SKILL.md)

> Translate x⁺=soft(x−h Aᵀ(Ax−b),hλ) for f=‖Ax−b‖²/2+λ‖x‖₁. Stop when the infinity norm of (x−x⁺)/h is at most 1e−10.

Use A=diag(1,2), b=(3,−2), λ=1, h=1/4 and x₀=0. The first step is (1/2,−3/4). The limit (2,−3/4) satisfies the subgradient equation. A single iteration must report the budget limit. Run with NumPy or call `ista(diag([1,2]),[3;-2],1,0.25,100,1e-10)` from scripts in MATLAB.

Run from this package in a full checkout.

```bash
python3 scripts/ista.py
```

For the independent MATLAB-compatible check call `check_ista` from the scripts folder in MATLAB, or run these commands with GNU Octave.

```bash
cd scripts
octave-cli -qf --eval "check_ista()"
```
