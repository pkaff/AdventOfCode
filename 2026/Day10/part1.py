import networkx as nx
DIRECTIONS = [1j, -1j, 1, -1]
mazes = open("input.txt", "r").read().split('\n\n')
mazes = [{complex(x, y): c  for y, row in enumerate(maze.split('\n')) for x, c in enumerate(row.strip()) if c != '#'} for maze in mazes]
graphs = [nx.Graph() for _ in range(len(mazes))]
starts = [sorted([pos for pos, c in maze.items() if c == '@'], key=lambda pos:pos.real) for maze in mazes]
stops = [sorted([pos for pos, c in maze.items() if c == 'S'], key=lambda pos:pos.real) for maze in mazes]
for i in range(len(mazes)):
    for coord in mazes[i]:
        for neighbor in [coord + dir for dir in DIRECTIONS if coord + dir in mazes[i]]:
            graphs[i].add_edge(coord, neighbor)
product = 1
for inner_starts, inner_stops, graph in zip(starts, stops, graphs):
    product *= sum([len(nx.shortest_path(graph, start, stop)) - 1 for start, stop in zip(inner_starts, inner_stops)])   
print(product)