import argparse
from functools import cache
from itertools import combinations
import json

import networkx as nx


def hamilton_cycles(graph):
    start = min(graph)

    @cache
    def completions(vertex, remaining):
        if not remaining:
            return int(graph.has_edge(vertex, start))
        return sum(completions(node, remaining - {node}) for node in graph[vertex]
                   if node in remaining)

    # 固定起点，每个无向圈的两个方向各计一次。
    directed = completions(start, frozenset(graph) - {start})
    independent = sum(len(cycle) == len(graph) for cycle in nx.simple_cycles(graph))
    if directed != 2 * independent:
        raise ArithmeticError("cycle counts disagree")
    return independent


def deletion_witness(graph):
    # 删除至少一半的点后，剩余分量数至多等于删除的点数。
    for size in range(1, (len(graph) + 1) // 2):
        for removed in combinations(sorted(graph), size):
            pieces = nx.number_connected_components(graph.subgraph(set(graph) - set(removed)))
            if pieces > size:
                return {"removed": list(removed), "components": pieces}
    return None


def forced_family(k, r):
    if type(k) is not int or type(r) is not int or k < 3 or not 0 <= r <= k:
        raise ValueError("require integers k>=3 and 0<=r<=k")
    graph = nx.complete_graph(range(1, k + 1))
    for i in range(1, k + 1):
        graph.add_edges_from([(0, k + i), (k + i, i)])
        if i <= r:
            graph.add_edge(0, i)
    return graph


def describe(graph):
    if (graph.is_directed() or graph.is_multigraph() or nx.number_of_selfloops(graph)
            or not 3 <= len(graph) <= 10 or not nx.is_connected(graph)):
        raise ValueError("require a connected simple undirected graph of order 3 to 10")
    graph = nx.convert_node_labels_to_integers(graph)
    hamilton = hamilton_cycles(graph)
    witness = deletion_witness(graph)
    cut = sorted(nx.articulation_points(graph))
    forced = [v for v in graph if sum(graph.degree(u) == 2 for u in graph[v]) >= 3]
    if hamilton and (cut or forced or witness):
        raise ArithmeticError("necessary condition contradicted a Hamilton cycle")
    return {
        "n": len(graph),
        "m": graph.number_of_edges(),
        "graph6": nx.to_graph6_bytes(graph, header=False).decode("ascii").strip(),
        "has_cycle": bool(nx.cycle_basis(graph)),
        "cut_vertices": cut,
        "hamilton_cycles": hamilton,
        "deletion_witness": witness,
        "forced_vertices": forced,
    }


def atlas_report(through, include_records=False):
    if type(through) is not int or not 3 <= through <= 7:
        raise ValueError("the atlas budget must be an integer from 3 to 7")
    records = []
    for index, graph in enumerate(nx.graph_atlas_g()):
        if 3 <= len(graph) <= through and nx.is_connected(graph):
            records.append({"atlas_id": index, **describe(graph)})
    records.sort(key=lambda row: (row["n"], row["m"], row["atlas_id"]))
    examples, by_order, missed = {}, {}, []
    for row in records:
        n = row["n"]
        counts = by_order.setdefault(n, {"connected": 0, "m_at_least_n": 0,
                                         "no_hamilton_among_m_at_least_n": 0})
        counts["connected"] += 1
        if row["has_cycle"] != (row["m"] >= n):
            raise ArithmeticError("connected cycle criterion disagrees with cycle basis")
        if not row["has_cycle"]:
            examples.setdefault("outside_edge_premise", row)
            continue
        counts["m_at_least_n"] += 1
        if row["hamilton_cycles"]:
            examples.setdefault("hamiltonian", row)
            continue
        counts["no_hamilton_among_m_at_least_n"] += 1
        examples.setdefault("cycle_without_hamilton", row)
        if not row["cut_vertices"]:
            examples.setdefault("no_cut_without_hamilton", row)
        if not row["deletion_witness"]:
            missed.append(row["atlas_id"])
            key = "forced_only" if row["forced_vertices"] else "neither_certificate"
            examples.setdefault(key, row)
    result = {
        "networkx": nx.__version__,
        "max_order": through,
        "by_order": by_order,
        "smallest_by_order_edges_atlas_id": examples,
        "nonhamiltonian_m_at_least_n_missed_by_deletion": missed,
    }
    if include_records:
        result["records"] = records
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Enumerate connected graph classes or inspect one graph.")
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--through", type=int, choices=range(3, 8))
    source.add_argument("--petersen", action="store_true")
    source.add_argument("--graph6", help="one graph6 encoding of a connected graph")
    parser.add_argument("--include-records", action="store_true")
    args = parser.parse_args()
    if args.through is not None:
        output = atlas_report(args.through, args.include_records)
    else:
        if args.include_records:
            parser.error("--include-records applies to the atlas only")
        selected = nx.petersen_graph() if args.petersen else nx.from_graph6_bytes(args.graph6.encode("ascii"))
        output = {"networkx": nx.__version__, **describe(selected)}
    print(json.dumps(output, indent=2))
