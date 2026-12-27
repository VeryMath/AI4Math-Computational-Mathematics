# 统计推断核查

[English](README.md) · [Agent 使用说明](SKILL.md) · [输入与解释](references/paired.md)

> 选中的 ADMM 规则是否在每个算例上都有改善？对新算例能得到什么结论？

[admm.csv](examples/admm.csv) 取自[公开调参记录](https://github.com/VeryMath/AI4Math-Evolving/blob/c0712dfe1197084c2ae3629a7cea0232308755f3/skills/openevolve-experiment-workflow/examples/admm-adaptive-rho-session/README.md#L182-L208)的 Boyd 和 best 两列。每行在同一随机种子和条件下比较迭代次数。表内六组配对完整。仅凭这张表无法确认独立抽样、是否排除过其他算例或调参集外的表现。本例复核公开记录，没有重跑 ADMM。

在本包目录运行以下命令。需要 Python 3.10+ 和 SciPy 1.10+。

```bash
python3 scripts/paired.py examples/admm.csv --design tuning --better lower
```

候选减基准的迭代次数为 −6、−5、+2、+7、0、−24。平均差为 −13/3，中位数为 −5/2。三组改善，两组退步，一组持平。去掉 seed59_cond120 后，平均差变为 −2/5。总计减少的 26 次中，有 24 次来自这个算例。

假设每个算例独立同分布，排除平局后，五组中有三组改善。以改善概率为 1/2 作双侧精确符号检验，得到 p=1。在非平局条件下，改善概率的 95% Clopper–Pearson 区间约为 [0.147, 0.947]。这些算例参与了规则选择，以上参考计算无法保证对总体的覆盖率，也无法证明等效性、总体平均效果、因果关系或新算例上的收益。

处理重复测量时，同一单位沿用相同的单位编号，每次观测使用独立编号。脚本先在单位内取平均。应核对这种加权方式是否符合目标，并根据应有记录检查整行缺失。检验推广能力需要固定规则、记录超时处理方式，并使用独立的新算例。
