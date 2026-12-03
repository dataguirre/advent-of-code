# Rewritten from aoc_day11.py
# Part 1 and part 2 use different examples (data/day11_example.txt and day11_example2.txt).
from typing import Any, Dict

import networkx as nx

EXPECTED1 = 5
EXPECTED2 = 2


def parse(data: str) -> nx.DiGraph:
    graph = {}
    for row in data.split("\n"):
        from_, to = row.split(": ")
        to = to.split(" ")
        graph[from_] = to
    G = nx.DiGraph()
    for node, neighbors in graph.items():
        for neighbor in neighbors:
            G.add_edge(node, neighbor)
    return G


def count_paths_dag(G: nx.DiGraph, source: Any, target: Any) -> int:
    """Count paths in a DAG from source to target using DP."""
    order = list(nx.topological_sort(G))
    dp: Dict[Any, int] = {v: 0 for v in order}
    dp[source] = 1

    for u in order:
        for v in G.successors(u):
            dp[v] += dp[u]

    return dp[target]


def part1(data: str):
    G = parse(data)
    return count_paths_dag(G, "you", "out")


def part2(data: str):
    G = parse(data)
    s, t = "svr", "out"
    # Paths through both fft and dac, in either order.
    return (
        count_paths_dag(G, s, "fft") * count_paths_dag(G, "fft", "dac") * count_paths_dag(G, "dac", t)
        + count_paths_dag(G, s, "dac") * count_paths_dag(G, "dac", "fft") * count_paths_dag(G, "fft", t)
    )
