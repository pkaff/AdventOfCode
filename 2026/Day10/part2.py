import heapq
from itertools import count
import networkx as nx
import sys
DIRECTIONS = [1j, -1j, 1, -1]
mazes = open("input.txt", "r").read().split('\n\n')
mazes = [{complex(x, y): c for y, row in enumerate(maze.split('\n')) for x, c in enumerate(row.strip()) if c != '#'} for maze in mazes]
starts = [sorted([pos for pos, c in maze.items() if c == '@'], key=lambda pos: pos.real) for maze in mazes]
stops = [sorted([pos for pos, c in maze.items() if c == 'S'], key=lambda pos: pos.real) for maze in mazes]

def solve(maze, inner_starts, inner_stops):
    G = nx.Graph()
    G.add_edges_from((p, p + d) for p in maze for d in DIRECTIONS if p + d in maze)

    start = tuple(inner_starts)
    goal = tuple(inner_stops)

    dist_to_goal = [nx.single_source_shortest_path_length(G, g) for g in goal]

    def heuristic(state):
        return max(d[s] for d, s in zip(dist_to_goal, state))

    h0 = heuristic(start)

    best = {start: 0}
    tie = count()  # complex numbers can't be compared, so break heap ties with a counter
    frontier = [(h0, 0, next(tie), start)]
    while frontier:
        _, steps, _, state = heapq.heappop(frontier)
        if state == goal:
            return steps
        if steps > best[state]:
            continue
        for d in DIRECTIONS:
            new_state = tuple([s + d if s + d in maze else s for s in state])
            new_steps = steps + 1
            if new_steps < best.get(new_state, sys.maxsize):
                best[new_state] = new_steps
                heapq.heappush(frontier, (new_steps + heuristic(new_state), new_steps, next(tie), new_state))

product = 1
for maze, inner_starts, inner_stops in zip(mazes, starts, stops):
    steps = solve(maze, inner_starts, inner_stops)
    product *= steps
print(product)