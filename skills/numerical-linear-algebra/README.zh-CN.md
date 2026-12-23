# numerical-linear-algebra

[English](README.md) · [执行说明](SKILL.md)

> 对 diag(1,10⁻¹⁰)x=(1,0) 的右端第二个分量增加 10⁻¹⁰，检查解的变化。

NumPy 算出的条件数为 10¹⁰。残差很小，解却改变了 1。相对阈值改为 10⁻⁸ 时只保留一个奇异方向。脚本另核对秩亏矩阵的最小范数解。

在完整仓库的当前技能目录运行以下命令。

```bash
python3 scripts/diagnose.py
```
