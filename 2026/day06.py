# Paste the example into data/dayNN_example.txt, then fill in the expected answers.
# If part 2 uses a different example, put it in data/dayNN_example2.txt
EXPECTED1 = 6
EXPECTED2 = None


def parse(data: str) -> list[str]:
    return data.splitlines()


from collections import defaultdict


def create_graph(lines, keep: set):
    graph = defaultdict(list)
    for line in lines:
        u, vs = line.split("-")
        vs = vs.split(",")
        for v in vs:
            if len(keep) == 0 or (u in keep and v in keep):
                graph[u].append(v)
                graph[v].append(u)
    return graph


def part1(data: str):
    lines = parse(data)
    keep = set()
    while True:
        graph = create_graph(lines, keep)
        max_connections = len(max(graph.items(), key=lambda x: len(x[1]))[1])
        keep = {
            id_
            for id_, connections in graph.items()
            if len(connections) == max_connections
        }
        if len(keep) == 1:
            return keep.pop()


def part2(data: str):
    lines = parse(data)
    return None
