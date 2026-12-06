import networkx as nx
input = [line.strip() for line in open("input.txt", "r").readlines()]
graph = nx.Graph()
for line in input:
    node, connections = line.split('-')
    node = int(node)
    connections = [int(n) for n in connections.split(',')]
    for neighbour in connections:
        graph.add_edge(node, neighbour)
corners = nx.periphery(graph)
fixed_positions = {1:(47,30), 2:(29,59), 3:(56,35)}
for corner in corners:
    dist1 = len(nx.shortest_path(graph, source=corner, target=1))
    dist2 = len(nx.shortest_path(graph, source=corner, target=2))
    dist3 = len(nx.shortest_path(graph, source=corner, target=3))
    if dist1 < dist3 and dist1 < dist2:
        bottom_left = corner
    if dist2 < dist3 and dist2 < dist1:
        top_left = corner
corners.remove(bottom_left)
corners.remove(top_left)
for corner in corners:
    dist1 = len(nx.shortest_path(graph, source=corner, target=1))
    dist2 = len(nx.shortest_path(graph, source=corner, target=2))
    if dist1 < dist2:
        bottom_right = corner
    else:
        top_right = corner
graph_width = len(nx.shortest_path(graph, source=nx.center(graph)[0], target=top_left)) - 1

top_left_d2 = len(nx.shortest_path(graph, source=top_left, target=2)) - 1
bottom_left_d2 = len(nx.shortest_path(graph, source=bottom_left, target=2)) - 1
left_side_dx2 = (top_left_d2 + bottom_left_d2 - graph_width) // 2
top_left_x = fixed_positions[2][0] - left_side_dx2
top_left_dy2 = (top_left_d2 - left_side_dx2)
top_left_y = fixed_positions[2][1] + top_left_dy2
bottom_left_x = top_left_x
bottom_left_y = top_left_y - graph_width
top_right_x = top_left_x + graph_width
top_right_y = top_left_y
bottom_right_x = top_right_x
bottom_right_y = bottom_left_y

dist_topleft = len(nx.shortest_path(graph, source=top_left, target=2026)) - 1
dist_bottomleft = len(nx.shortest_path(graph, source=bottom_left, target=2026)) - 1
dist_topright = len(nx.shortest_path(graph, source=top_right, target=2026)) - 1
dist_bottomright = len(nx.shortest_path(graph, source=bottom_right, target=2026)) - 1
for x in range(top_left_x, top_left_x + graph_width + 1):
    for y in range(top_left_y - graph_width, top_left_y + 1):
        if abs(x - top_left_x) + abs(y - top_left_y) != dist_topleft:
            continue
        if abs(x - bottom_left_x) + abs(y - bottom_left_y) != dist_bottomleft:
            continue
        if abs(x - top_right_x) + abs(y - top_right_y) != dist_topright:
            continue
        if abs(x - bottom_right_x) + abs(y - bottom_right_y) != dist_bottomright:
            continue
        print(x,y)
        exit(0)
