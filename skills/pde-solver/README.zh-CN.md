# pde-solver

[English](README.md) · [执行说明](SKILL.md)

> 在单位正方形上求解 −Δu=2π²sin(πx)sin(πy)，边界取 x+y。

精确解为 x+y+sin(πx)sin(πy)。NumPy 和 SciPy 的网格加密结果应显示最大误差约缩小为四分之一。零源项时还要能恢复仿射解，借此检查边界项。

在完整仓库的当前技能目录运行以下命令。

```bash
python3 scripts/poisson.py
```
