# 数学例子实验室

[English](README.md) · [Agent 使用说明](SKILL.md)

> 请构造例子区分有圈、无割点和存在 Hamilton 圈。连通简单图的边数不少于顶点数，能否保证有经过全部顶点的圈？

对至少有三个顶点的连通简单无向图，m≥n 可以保证有圈。三角形外接一条悬挂边后，删除割点会使图断开，所以图中没有 Hamilton 圈。增加无割点条件后，完全二部图 K₂,₃ 仍然给出反例。二部图中的圈必须交替经过两侧，两侧顶点数不同就无法覆盖全部顶点。

| 图 | m≥n | 有圈 | 无割点 | 有 Hamilton 圈 |
| --- | --- | --- | --- | --- |
| 三顶点路径 | 否 | 否 | 否 | 否 |
| 三角形 | 是 | 是 | 是 | 是 |
| 三角形外接一条悬挂边 | 是 | 是 | 否 | 否 |
| K₂,₃ | 是 | 是 | 是 | 否 |

在本包目录运行以下命令。需要 Python 3.10+ 和 NetworkX 3.2+。第一条命令使用 [Graph Atlas](https://networkx.org/documentation/stable/reference/generated/networkx.generators.atlas.graph_atlas_g.html)，每个同构类取一个代表，依次按顶点数、边数和图集编号排列。增加 `--include-records` 可查看所有图的编码和核验结果。第二条命令用 graph6 编码复查 K₂,₃。

```bash
python3 scripts/graphs.py --through 7
python3 scripts/graphs.py --graph6 'D]o'
python3 scripts/graphs.py --petersen
```

三至七个顶点的图中有 971 个同构类满足 m≥n，其中 528 个没有 Hamilton 圈。原命题的最小反例有四个顶点，增加无割点条件后的最小反例有五个顶点。删点判据遗漏四个反例，见[图族构造和证明](references/graph-family.md)。删点和强制边两条判据都无法排除 Petersen 图，两种独立计数方法给出的 Hamilton 圈数均为零。图集中的覆盖结果只适用于已检查的范围。
