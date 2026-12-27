# Mathematical example lab

[中文](README.zh-CN.md) · [Agent instructions](SKILL.md)

> Build examples separating a cycle, absence of cut vertices and a Hamilton cycle. Does a connected simple graph with at least as many edges as vertices always have a spanning cycle?

For connected simple undirected graphs of order at least three, m≥n guarantees a cycle. A triangle with a pendant edge refutes the spanning claim. Removing its cut vertex disconnects the graph. Strengthening the premise to no cut vertex still admits K₂,₃. Its bipartition sizes differ, while a cycle alternates sides.

| Graph | m≥n | Cycle | No cut vertex | Hamilton cycle |
| --- | --- | --- | --- | --- |
| Three-vertex path | No | No | No | No |
| Triangle | Yes | Yes | Yes | Yes |
| Triangle with a pendant edge | Yes | Yes | No | No |
| K₂,₃ | Yes | Yes | Yes | No |

Use Python 3.10+ and NetworkX 3.2+ from this package. The first command checks one [Graph Atlas](https://networkx.org/documentation/stable/reference/generated/networkx.generators.atlas.graph_atlas_g.html) representative per isomorphism class, ranking by vertex count, edge count and atlas index. Add `--include-records` for all encodings and checks. The second command replays K₂,₃ from graph6.

```bash
python3 scripts/graphs.py --through 7
python3 scripts/graphs.py --graph6 'D]o'
python3 scripts/graphs.py --petersen
```

Of 971 classes meeting m≥n at orders 3–7, 528 lack a spanning cycle. The smallest failures appear at orders 4 and 5 for the original and strengthened premises. Four failures escape every deletion test. See [the family and proof](references/graph-family.md). Both the deletion and forced-edge rules miss the Petersen graph, whose two cycle counts are zero. Atlas coverage gives no general sufficiency claim.
