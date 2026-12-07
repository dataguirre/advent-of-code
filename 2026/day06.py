# Paste the example into data/dayNN_example.txt, then fill in the expected answers.
# If part 2 uses a different example, put it in data/dayNN_example2.txt
EXPECTED1 = 6
EXPECTED2 = (12, 22)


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


# %%

import networkx as nx
from collections import deque


# def part2(data: str):
#     lines = parse(data)
#     edges = []
#     for line in lines:
#         u, vs = line.split("-")
#         vs = vs.split(",")
#         for v in vs:
#             edges.append((int(u), int(v), 1))
#     G = nx.Graph()
#     G.add_weighted_edges_from(edges)
#     length = dict(nx.all_pairs_dijkstra_path_length(G))
#     # example
#     # state = ((2, 10, 22), (3, 12, 20), (1, 11, 20))
#     state = ((1, 47, 30), (3, 56, 35), (2, 29, 59))
#     queue = deque([state])
#     possible_coord = set()
#     while len(state) < len(G):
#         state = queue.popleft()
#         id_, x, y = state[-1]
#         for neighbor in G[id_]:
#             for new_pos in ((x, y + 1), (x, y - 1), (x - 1, y), (x + 1, y)):
#                 new_coord = (neighbor, *new_pos)
#                 new_state = (*state, *(new_coord,))
#                 if is_valid_state(new_state, length):
#                     queue.append(new_state)

#     # example
#     # target_id = 7
#     target_id = 2026
#     for id_, x, y in state:
#         if id_ == target_id:
#             return (x, y)
#     return -1


# def is_valid_state(state: tuple[tuple], length: dict) -> bool:
#     # print(f"evaluating state: {state}")
#     # take the latest coordinate id
#     id_, x, y = state[-1]
#     # example
#     # if x < 10 or x > 12 or y < 19 or y > 22:
#     #     return False
#     if x < 29 or x > 56 or y < 30 or y > 59:
#         return False
#     # # check against the previous state (which is consistent...) O(V)
#     for id_2, x2, y2 in state[:-1]:
#         distance_in_coord = abs(x2 - x) + abs(y2 - y)
#         if (
#             (length[id_][id_2] != distance_in_coord)
#             or ((x, y) == (x2, y2))
#             or (id_ == id_2)
#         ):
#             return False
#     return True


def part2(data: str):
    lines = parse(data)
    edges = []
    for line in lines:
        u, vs = line.split("-")
        vs = vs.split(",")
        for v in vs:
            edges.append((int(u), int(v), 1))
    G = nx.Graph()
    G.add_weighted_edges_from(edges)
    length = dict(nx.all_pairs_dijkstra_path_length(G))
    # Example
    # A_id, Ax, Ay = (1, 11, 20)
    # B_id, Bx, By = (2, 10, 22)
    # C_id, Cx, Cy = (3, 12, 20)
    # target_id = 7
    A_id, Ax, Ay = (1, 47, 30)
    B_id, Bx, By = (2, 29, 59)
    C_id, Cx, Cy = (3, 56, 35)
    A = (A_id, Ax, Ay)
    B = (B_id, Bx, By)
    C = (C_id, Cx, Cy)
    target_id = 2026
    min_x = min_y = float("inf")
    max_x = max_y = float("-inf")
    for x in range(min(Ax, Bx, Cx), max(Ax, Bx, Cx) + 1):
        for y in range(min(Ay, By, Cy), max(Ay, By, Cy) + 1):
            if (
                (length[target_id][A_id] == abs(Ax - x) + abs(Ay - y))
                and (length[target_id][B_id] == abs(Bx - x) + abs(By - y))
                and (length[target_id][C_id] == abs(Cx - x) + abs(Cy - y))
            ):
                min_x, min_y = min(min_x, x), min(min_y, y)
                max_x, max_y = max(max_x, x), max(max_y, y)

    def is_valid_state(state: tuple[tuple], length: dict) -> bool:
        # print(f"evaluating state: {state}")
        # take the latest coordinate id
        id_, x, y = state[-1]
        # example
        # if x < 10 or x > 12 or y < 19 or y > 22:
        #     return False
        if x < min_x or x > max_x or y < min_y or y > max_y:
            return False
        # # check against the previous state (which is consistent...) O(V)
        for id_2, x2, y2 in state[:-1]:
            distance_in_coord = abs(x2 - x) + abs(y2 - y)
            if (
                (length[id_][id_2] != distance_in_coord)
                or ((x, y) == (x2, y2))
                or (id_ == id_2)
            ):
                return False
        return True


    endpoints = []
    for id_, v in length[2].items():
        if (
            v == 8
            and (length[target_id][A_id] == length[id_][A_id])
            and (length[target_id][B_id] == length[id_][B_id])
            and (length[target_id][C_id] == length[id_][C_id])
        ):
            endpoints.append(id_)
    breakpoint()
    for endpoint in endpoints:
        t_paths = sum(1 for path in nx.all_simple_paths(G, 2, target=endpoint, cutoff=9) if len(path) == 9)
        print(endpoint, t_paths)
    # edges = list(nx.bfs_tree(G, source=2, depth_limit=8).edges())
    # G_ = nx.Graph()
    # G_.add_edges_from(edges)
    # sp = dict(nx.single_source_all_shortest_paths(G_, source=2))
    # for sp_, v in sp.items():
    #     if sp_ in endpoints:
    #         print(sp_, len(v))
    breakpoint()
    
    state = ((2, 29, 59),)
    queue = deque([state])

    while len(state) < len(G_):
        state = queue.popleft()
        id_, x, y = state[-1]
        for neighbor in G_[id_]:
            for new_pos in ((x, y - 1), (x + 1, y)):
                new_coord = (neighbor, *new_pos)
                new_state = (*state, *(new_coord,))
                if is_valid_state(new_state, length):
                    queue.append(new_state)

    for id_, x, y in state:
        if id_ == target_id:
            return (x, y)

    return None
