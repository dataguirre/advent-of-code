# Paste the example into data/dayNN_example.txt, then fill in the expected answers.
# If part 2 uses a different example, put it in data/dayNN_example2.txt
EXPECTED1 = 10185, 13797
EXPECTED2 = 10185, 13797


def parse(data: str) -> list[str]:
    return data.splitlines()


import networkx as nx


def part1(data: str, target ="SHOVEL"):
    lines = parse(data)
    relations = {}
    edges = []
    for line in lines:
        split_line = line.split(" ")
        if "at" in line:
            coord1, coord2 = split_line[-1].split(",")
            relations[split_line[0]] = {
                "type": "at",
                "coord": (int(coord1), int(coord2)),
            }

        elif "from" in line:
            shift_x, shift_y = split_line[2].split(",")
            if "+" in shift_x:
                shift_x = shift_x[1:]
            if "+" in shift_y:
                shift_y = shift_y[1:]
            shift = (int(shift_x), int(shift_y))
            relations[split_line[0]] = {
                "type": "from",
                "origin": split_line[-1],
                "shift": shift,
            }
            edges.append((split_line[0], split_line[-1]))
        elif "between" in line:
            relations[split_line[0]] = {
                "type": "between",
                "between": (split_line[-1], split_line[-3]),
            }
            edges.append((split_line[0], split_line[-1]))
            edges.append((split_line[0], split_line[-3]))
    G = nx.DiGraph()
    G.add_edges_from(edges)
    filtered_edges = list(nx.edge_bfs(G, source=target))
    G = nx.DiGraph()
    G.add_edges_from(filtered_edges)
    positions = {}
    for node in list(nx.topological_sort(G.reverse())):
        if relations[node]["type"] == "at":
            positions[node] = relations[node]["coord"]
        elif relations[node]["type"] == "from":
            x, y = positions[relations[node]["origin"]]
            shift = relations[node]["shift"]
            positions[node] = (x + shift[0], y + shift[1])
        elif relations[node]["type"] == "between":
            node_A, node_B = relations[node]["between"]
            A, B = positions[node_A], positions[node_B]
            midpoint = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
            positions[node] = midpoint

    return tuple(map(int, positions[target]))


from collections import defaultdict, deque


def part2(data: str):
    lines = parse(data)

    relations = defaultdict(list)
    edges = []
    for line in lines:
        split_line = line.split(" ")
        if "at" in line:
            coord1, coord2 = split_line[-1].split(",")
            relations[split_line[0]].append(
                {
                    "type": "at",
                    "coord": (int(coord1), int(coord2)),
                }
            )

        elif "from" in line:
            shift_x, shift_y = split_line[2].split(",")
            if "+" in shift_x:
                shift_x = shift_x[1:]
            if "+" in shift_y:
                shift_y = shift_y[1:]
            shift = (int(shift_x), int(shift_y))
            relations[split_line[0]].append(
                {
                    "type": "from",
                    "origin": split_line[-1],
                    "shift": shift,
                }
            )
            if split_line[-1] not in relations:
                relations[split_line[-1]].append({"type": "not mapped"})
            edges.append((split_line[0], split_line[-1]))
        elif "between" in line:
            relations[split_line[0]].append(
                {
                    "type": "between",
                    "between": (split_line[-1], split_line[-3]),
                }
            )
            if split_line[-1] not in relations:
                relations[split_line[-1]].append({"type": "not mapped"})
            if split_line[-3] not in relations:
                relations[split_line[-3]].append({"type": "not mapped"})
            edges.append((split_line[0], split_line[-1]))
            edges.append((split_line[0], split_line[-3]))
    G = nx.DiGraph()
    G.add_edges_from(edges)
    positions = {}
    Gx = nx.DiGraph()
    nodes = list(nx.bfs_tree(G.to_undirected(), "X"))
    Gx.add_edges_from(
        [edge for edge in G.edges() if edge[0] in nodes or edge[1] in nodes]
    )
    for node in list(nx.topological_sort(Gx.reverse())):
        for relation in relations[node]:
            if relation["type"] == "not mapped":
                continue
            elif relation["type"] == "at":
                positions[node] = relation["coord"]
            elif relation["type"] == "from":
                # puede que del from no exista...
                if relation["origin"] not in positions:
                    continue
                x, y = positions[relation["origin"]]
                shift = relation["shift"]
                positions[node] = (x + shift[0], y + shift[1])
            elif relation["type"] == "between":
                node_A, node_B = relation["between"]
                if node_A not in positions or node_B not in positions:
                    continue
                A, B = positions[node_A], positions[node_B]
                midpoint = ((A[0] + B[0]) / 2, (A[1] + B[1]) / 2)
                positions[node] = midpoint

    queue = deque([])
    for node in positions:
        for relation in relations[node]:
            if relation["type"] == "from":
                queue.append(node)
            if (relation["type"] == "between") and (
                relation["between"][0] in positions
                or relation["between"][1] in positions
            ):
                queue.append(node)

    visited = set(queue)
    while len(queue) > 0:
        node = queue.popleft()
        for relation in relations[node]:
            if relation["type"] == "from":
                shift = relation["shift"]
                if relation["origin"] not in positions:
                    positions[relation["origin"]] = (x - shift[0], y - shift[1])
                    queue.append(relation["origin"])
            if relation["type"] == "between":
                node_A, node_B = relation["between"]
                C = positions[node]
                if node_A in positions and node_B in positions:
                    continue
                elif node_A in positions:
                    A = positions[node_A]
                    B = (2 * C[0] - A[0], 2 * C[1] - A[1])
                    positions[node_B] = B
                    queue.append(node_B)
                elif node_B in positions:
                    B = positions[node_B]
                    A = (2 * C[0] - B[0], 2 * C[1] - B[1])
                    positions[node_A] = A
                    queue.append(node_A)
    breakpoint()

    print(Gx, len(positions))
    return positions["X"]


def operate():
    return


def operate_inv():
    return


# def part2(data: str):

#     ### Tener 2 grafos:
#     ### dirigido que aplica la operacion
#     ### dirigido que aplica la operacion inversa
#     ### mientras haya nuevas operaciones, seguir jugando con el flujo
#     lines = parse(data)

#     attrs = defaultdict(dict)
#     G = nx.DiGraph()
#     for line in lines:
#         split_line = line.split(" ")
#         if "at" in line:
#             coord1, coord2 = split_line[-1].split(",")
#             attrs[split_line[0]]["position"] = (int(coord1), int(coord2))
#         elif "from" in line:
#             shift_x, shift_y = split_line[2].split(",")
#             if "+" in shift_x:
#                 shift_x = shift_x[1:]
#             if "+" in shift_y:
#                 shift_y = shift_y[1:]
#             shift = (int(shift_x), int(shift_y))
#             G.add_edge(split_line[-1], split_line[0], shift=shift)
#         elif "between" in line:
#             if "between" in attrs[split_line[0]]:
#                 attrs[split_line[0]]["between"].append((split_line[-1], split_line[-3]))
#             else:
#                 attrs[split_line[0]]["between"] = [(split_line[-1], split_line[-3])]

#             # attrs[split_line[-1]]["dup"] = (split_line[0], split_line[-3])
#             # attrs[split_line[-3]]["dup"] = (split_line[0], split_line[-1])
#             G.add_edge(split_line[-1], split_line[0], type_="b")
#             G.add_edge(split_line[-3], split_line[0], type_="b")
#     nx.set_node_attributes(G, attrs)
#     unique = set()
#     for node, data in attrs.items():
#         if "between" in data:
#             number_betweens = set(v for pair in data["between"] for v in pair)
#             unique.add(len(number_betweens))
#             print(len(number_betweens))
#     #         if len(number_betweens) %2 != 0:
#     #             breakpoint()

#     # breakpoint()

#     print(unique)
#     nodes = list(nx.bfs_tree(G.to_undirected(), source="X"))
#     G_ = G.subgraph(nodes)
    
#     total_positions = sum(1 for node, v in G_.nodes(data="position") if v is not None)
#     breakpoint()
    

#     while True:
#         for u, v, data_ in G_.edges(data=True):
#             if "shift" in data_:
#                 # propagate shift forward
#                 if "position" in G_.nodes[u] and "position" not in G_.nodes[v]:
#                     x, y = G_.nodes[u]["position"]
#                     dx, dy = data_["shift"]
#                     G_.nodes[v]["position"] = (x + dx, y + dy)
#                 # propagate shift backward
#                 if "position" in G_.nodes[v] and "position" not in G_.nodes[u]:
#                     x, y = G_.nodes[v]["position"]
#                     dx, dy = data_["shift"]
#                     G_.nodes[u]["position"] = (x - dx, y - dy)

#             # analize between
#             elif "type_" in data_:
#                 node_B = v
#                 mapper_between = {}
#                 points_with_coord = []
#                 for node_A, node_C in G_.nodes[node_B]["between"]:
#                     # solve analytically:
#                     if node_A in mapper_between:
#                         # node C es equivalente al compañero de node_A
#                         other = mapper_between[node_A]
#                         if "position" in G_.nodes[other]:
#                             G_.nodes[node_C]["position"] = G_.nodes[other]["position"]
#                         elif "position" in G_.nodes[node_C]:
#                             G_.nodes[other]["position"] = G_.nodes[node_C]["position"]
#                     elif node_C in mapper_between:
#                         # node A es equivalente al compañero de node C
#                         other = mapper_between[node_C]
#                         if "position" in G_.nodes[other]:
#                             G_.nodes[node_A]["position"] = G_.nodes[other]["position"]
#                         elif "position" in G_.nodes[node_A]:
#                             G_.nodes[other]["position"] = G_.nodes[node_A]["position"]
#                     else:
#                         mapper_between[node_A] = node_C
#                         mapper_between[node_C] = node_A

#                     if (
#                         "position" in G_.nodes[node_A]
#                         and "position" in G_.nodes[node_C]
#                         and "position" in G_.nodes[node_B]
#                     ):
#                         continue
#                     if (
#                         "position" in G_.nodes[node_A]
#                         and "position" in G_.nodes[node_C]
#                     ):
#                         A, C = (
#                             G_.nodes[node_A]["position"],
#                             G_.nodes[node_C]["position"],
#                         )
#                         B = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2)
#                         G_.nodes[node_B]["position"] = B

#                     elif (
#                         "position" in G_.nodes[node_A]
#                         and "position" in G_.nodes[node_B]
#                     ):
#                         A, B = (
#                             G_.nodes[node_A]["position"],
#                             G_.nodes[node_B]["position"],
#                         )
#                         C = (2 * B[0] - A[0], 2 * B[1] - A[1])
#                         G_.nodes[node_C]["position"] = C

#                     elif (
#                         "position" in G_.nodes[node_B]
#                         and "position" in G_.nodes[node_C]
#                     ):
#                         B, C = (
#                             G_.nodes[node_B]["position"],
#                             G_.nodes[node_C]["position"],
#                         )
#                         A = (2 * B[0] - C[0], 2 * B[1] - C[1])
#                         G_.nodes[node_C]["position"] = C

#             for node, data in G_.nodes(data=True):
#                 if len(data["between"]) > 1:
#                     breakpoint()

#                 # breakpoint()

#             if (
#                 "position" in G_.nodes[node_A]
#                 and "position" in G_.nodes[node_C]
#                 and "position" not in G_.nodes[node_B]
#             ):
#                 # print(len(points_with_coord))
#                 if len(points_with_coord) == 2:
#                     # breakpoint()

#                     node_B_position = interseccion_puntos(*points_with_coord)
#                     G_.nodes[node_B]["position"] = node_B_position
#                     points_with_coord = []
#                 else:
#                     points_with_coord.append(G_.nodes[node_A]["position"])
#                     points_with_coord.append(G_.nodes[node_C]["position"])
#         new_total_positions = sum(
#             1 for node, v in G_.nodes(data="position") if v is not None
#         )
#         # print(new_total_positions)
#     # print(total_positions)
#     # breakpoint()


# import numpy as np


# def recta_general(p1, p2):
#     # Devuelve (a, b, c) para ax + by = c
#     x1, y1 = p1
#     x2, y2 = p2
#     a = y2 - y1
#     b = x1 - x2
#     c = a * x1 + b * y1
#     return a, b, c


# def interseccion_puntos(p1, p2, p3, p4):
#     a1, b1, c1 = recta_general(p1, p2)
#     a2, b2, c2 = recta_general(p3, p4)
#     A = np.array([[a1, b1], [a2, b2]], dtype=float)
#     b = np.array([c1, c2], dtype=float)
#     if np.isclose(np.linalg.det(A), 0):
#         return None
#     x, y = np.linalg.solve(A, b)
#     return (int(x), int(y))


from collections import deque, defaultdict


def part2(data: str):
    # Reducir el grafo con biyecciones del input...
    i = 0
    while True:
        n_data, mapped_target = clean_data(data)
        i+=1
        if n_data == data:
            break
        data = n_data

    G = nx.DiGraph()
    lines = parse(data)
    for line in lines:
        if "between" in line or "at" in line:
            node, info = extract_node_info(line)
            G.add_node(node, **info)
            if "between" in info:
                G.add_nodes_from(info["between"])
        else:
            u, v, info = extract_shift(line)
            G.add_edge(u, v, **info)

    while "position" not in G.nodes["X"]:
        any_update = False
        # propagate shifts
        for u, v, edge_info in G.edges(data=True):
            u_info = G.nodes[u]
            v_info = G.nodes[v]
            dx, dy = edge_info["shift"]
            if ("position" in u_info and "position" in v_info) or ("position" not in u_info and "position" not in v_info):
                continue
            any_update = True
            
            # direct
            if "position" in u_info:
                x, y = u_info["position"]
                v_info["position"] = (x+dx, y+dy)
                
            # reversed
            if "position" in v_info:
                x, y = v_info["position"]
                u_info["position"] = (x-dx, y-dy)
            
        # calculate betweeness
        for nodeB, node_info in G.nodes(data=True):
            if "between" in node_info and "position" not in node_info:
                nodeA, nodeC = node_info["between"]
                A, C = G.nodes[nodeA].get("position"), G.nodes[nodeC].get("position")
                
                if A and C :
                    any_update = True
                    B = ((A[0] + C[0]) / 2, (A[1] + C[1]) / 2)
                    G.nodes[nodeB]["position"] = B
        if not any_update:
            print(f"SAD: total positions reached {sum(1 for _,inf in G.nodes(data=True) if 'position' in inf)}")
            
    return part1(n_data, target=mapped_target)
        

def clean_data(data):
    lines = parse(data)
    incongruences = defaultdict(set)
    for line in lines:
        if "between" in line:
            left, right = line.split(" is between ")
            left, right = (
                left.strip(),
                ",".join(sorted(right.split(" and "))).strip(),
            )
            left = (f"{left} between",)
            right = (f"between {right}",)
            incongruences[left].add(right)
            incongruences[right].add(left)
    
        elif "from" in line:
            left, right = line.split(" from ")
            left, right = (
                left.strip(),
                right.strip(),
            )
            left = (left,)
            right = (f"from {right}",)
            incongruences[left].add(right)
            incongruences[right].add(left)

    equiv = defaultdict(set)
    # Filter correct input outpus
    for input_, output in incongruences.items():
        if len(output) == 1:
            continue
        # izq a derecha
        elif "between" in input_[0] and "," not in input_[0]:
                between = [out[0].split("between ")[1].split(",") for out in output]
                for i, (node1, node2) in enumerate(between):
                    for j in range(i+1, len(between)):
                        node3, node4 = between[j]
                        if node1==node3:
                            equiv[node2].add(node4)
                            equiv[node4].add(node2)
                        elif node2==node4:
                            equiv[node1].add(node3)
                            equiv[node3].add(node1)

        # derecha a izq
        elif "between" in input_[0] and "," in input_[0]:
            output = [out[0].split(" ")[0] for out in output]
            for i, out1 in enumerate(output):
                for j in range(i+1, len(output)):
                    out2 = output[j]
                    equiv[out1].add(out2)
                    equiv[out2].add(out1)

        # izq a derecha
        elif "+" in input_[0]:
            output = [out[0].split("from")[1].strip() for out in output]
            for i, out1 in enumerate(output):
                for j in range(i+1, len(output)):
                    out2 = output[j]
                    equiv[out1].add(out2)
                    equiv[out2].add(out1)

        # izq a derecha
        elif "from" in input_[0]:            
            output = [out[0].split("is")[0].strip() for out in output]
            for i, out1 in enumerate(output):
                for j in range(i+1, len(output)):
                    out2 = output[j]
                    equiv[out1].add(out2)
                    equiv[out2].add(out1)    

    
    # for renaming all the strings, to keep it as bijections...
    mapper = {}
    while equiv:
        main_node, equivalent_nodes = equiv.popitem()
        # BFS
        queue = deque(equivalent_nodes)
        while len(queue):
            node = queue.popleft()
            mapper[node] = main_node
            if node in equiv:
                equivalent_nodes = equiv.pop(node)
                for node in equivalent_nodes:
                    if node not in mapper and not node not in queue:
                        queue.append(node)


    return "\n".join(remap_nodes(l, mapper) for l in lines), mapper.get("X", "X")



# chatgpt gave me this, i dont want to do this boring regex...
import re
def remap_nodes(line: str, mapper: dict[str, str]) -> str:
    """Replace mapped identifiers while preserving the original format."""
    pattern = r"\b[A-Z]{2,}\b"

    return re.sub(
        pattern,
        lambda match: mapper.get(match.group(0), match.group(0)),
        line,
    )



def extract_node_info(line: str) -> tuple[str, dict] | None:
    """Extract a node and its attributes from a line."""
    line = line.strip()

    # Position: "A is at 10606,13707"
    match = re.match(r"^(\w+) is at ([+-]?\d+),\s*([+-]?\d+)$", line)
    if match:
        node, x, y = match.groups()
        return (node, {"position": (int(x), int(y))})

    # Between: "SHOVEL is between F and C"
    match = re.match(r"^(\w+) is between (\w+) and (\w+)$", line)
    if match:
        node, left, right = match.groups()
        return (node, {"between": (left, right)})

    return None

def extract_shift(line: str) -> list[tuple[str, str, dict]]:
    """Extract directed edges and their associated descriptions."""
    line = line.strip()

    # Shift
    match = re.match(
        r"^(\w+) is ([+-]?\d+),([+-]?\d+) from (\w+)$",
        line,
    )
    if match:
        u, dx, dy, v = match.groups()
        return (v, u, {"shift": (int(dx), int(dy))})



