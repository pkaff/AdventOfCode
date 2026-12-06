import networkx as nx
input = [line.strip() for line in open("input.txt", "r").readlines()]
graph = nx.Graph()
for line in input:
    node, connections = line.split('-')
    node = int(node)
    connections = [int(n) for n in connections.split(',')]
    for neighbour in connections:
        graph.add_edge(node, neighbour)
print(nx.center(graph))