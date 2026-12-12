import networkx as nx
DIRECTIONS = [1, -1, 1j, -1j]
inputs = open("input.txt", "r").read().split('\n\n\n')
mundane_maps = {}
recursive_maps = {}
for room in inputs:
    name, recursive, mundane = room.split('\n\n')
    name = name[-3]
    mundane_maps[name] = {complex(x, y) for y, row in enumerate(mundane.split('\n')) for x, c in enumerate(row) if c == '.'}
    recursive_maps[name] = {complex(x, y) : m for y, row in enumerate(recursive.split('\n')) for x, m in enumerate(row)}

# All rooms same size and door at mid point
maxX = int(max(recursive_maps['T'], key=lambda c: c.real).real) + 1
get_door = lambda d : complex(maxX // 2 * (1 + d.real), maxX // 2 * (1 + d.imag))

def get_distances(graph, doors):
    graph.add_nodes_from(doors.values())
    ret = {}
    for d1, d1_pos in doors.items():
        for dist in [nx.single_source_dijkstra_path_length(graph, d1_pos)]:
            for d2, d2_pos in doors.items():
                if d1 != d2 and d2_pos in dist:
                    ret[(d1, d2)] = dist[d2_pos]
    return ret

mundane_maps_paths = {}
for name, mundane_map in mundane_maps.items():
    graph = nx.Graph()
    for c in mundane_map:
        for d in DIRECTIONS:
            if c + d in mundane_map:
                graph.add_edge(c, c + d)
    door_nodes = {d: get_door(d) for d in DIRECTIONS}
    mundane_maps_paths[name] = get_distances(graph, door_nodes)

for _ in range(8 + 1):
    new_dists = {}
    for name, recursive_map in recursive_maps.items():
        graph = nx.Graph()
        for pos, recursive_name in recursive_map.items():
            graph.add_weighted_edges_from(((pos, p1), (pos, p2), dist) for (p1, p2), dist in mundane_maps_paths[recursive_name].items())
            for d in DIRECTIONS:
                if pos + d in recursive_map:
                    graph.add_edge((pos, d), (pos + d, -d), weight=1)
        door_nodes = {d: (get_door(d), d) for d in DIRECTIONS}
        new_dists[name] = get_distances(graph, door_nodes) 
    mundane_maps_paths = new_dists
print(mundane_maps_paths['T'][(-1, 1)])