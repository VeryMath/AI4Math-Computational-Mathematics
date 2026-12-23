# algorithm-to-code

[English](README.md) · [执行说明](SKILL.md)

> 把 Lasso 更新 x⁺=soft(x−h Aᵀ(Ax−b),hλ) 翻译成 Python 和 MATLAB，用 (x−x⁺)/h 的无穷范数判断停止。

损失为平方残差的一半加 λ‖x‖₁。取 A=diag(1,2)、b=(3,−2)、λ=1、h=1/4，初值为零。首步为 (1/2,−3/4)，极限为 (2,−3/4)。只允许一步时应报告预算耗尽。Python 需要 NumPy。在 MATLAB 的 scripts 目录运行 `ista(diag([1,2]),[3;-2],1,0.25,100,1e-10)`。

在完整仓库的当前技能目录运行以下命令。

```bash
python3 scripts/ista.py
```

在 MATLAB 的 scripts 目录运行 `check_ista`，或使用 GNU Octave 运行以下命令，核对首步、最优性和预算耗尽的情形。

```bash
cd scripts
octave-cli -qf --eval "check_ista()"
```
