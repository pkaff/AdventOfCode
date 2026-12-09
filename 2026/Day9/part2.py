import sys
sys.setrecursionlimit(10000)
DIRECTIONS = [1j, -1j, 1, -1]
global_board = {complex(x, y): c for y, row in enumerate(open("input.txt", "r").readlines()) for x, c in enumerate(row.strip())}

maxY = int(max(global_board.keys(), key=lambda coord: coord.imag).imag)
maxX = int(max(global_board.keys(), key=lambda coord: coord.real).real)

def print_board(board):
    s = ''
    for y in range(maxY + 1):
        for x in range(maxX + 1):
            s += board[complex(x,y)]
        s += "\n"
    print(s)

SHAPES = {'|': {1j, -1j}, '-': {1, -1},
          'F': {1, 1j}, '7': {-1, 1j},
          'L': {1, -1j}, 'J': {-1, -1j}}

def propagate(candidates, queue):
    while queue:
        pos = queue.pop()
        for d in DIRECTIONS:
            neighbor_pos = pos + d
            pos_dirs = {d in SHAPES[c] for c in candidates[pos]}
            neighbor_dirs = {-d in SHAPES[c] for c in candidates[neighbor_pos]} if neighbor_pos in candidates else {False}
            # both sides must agree on the edge
            allowed = pos_dirs & neighbor_dirs
            if not allowed:
                return False
            new_pos = [c for c in candidates[pos] if (d in SHAPES[c]) in allowed]
            if len(new_pos) < len(candidates[pos]):
                # Re-propagate pos and its neighbors if candidates were reduced
                candidates[pos] = new_pos
                queue.append(pos)
                queue.extend(pos + e for e in DIRECTIONS if pos + e in candidates)
            if neighbor_pos in candidates:
                new_neighbor_pos = [c for c in candidates[neighbor_pos] if (-d in SHAPES[c]) in allowed]
                if len(new_neighbor_pos) < len(candidates[neighbor_pos]):
                    # Re-propagate neighbor_pos and its neighbors if candidates were reduced
                    candidates[neighbor_pos] = new_neighbor_pos
                    queue.append(neighbor_pos)
                    queue.extend(neighbor_pos + e for e in DIRECTIONS if neighbor_pos + e in candidates)
    return True

def walk(candidates, start, d, seen):
    pos = start
    count = 0
    while True:
        seen.add(pos)
        count += 1
        pos += d
        if pos == start:
            return count, True
        if len(candidates[pos]) != 1:
            return count, False
        d = (SHAPES[candidates[pos][0]] - {-d}).pop()

def has_premature_loop(candidates):
    total = len(candidates)
    seen = set()
    for pos, cs in candidates.items():
        if len(cs) != 1 or pos in seen:
            continue
        d1, _ = SHAPES[cs[0]]
        count, closed = walk(candidates, pos, d1, seen)
        if closed:
            if count < total:
                return True
    return False

def solve(candidates):
    if has_premature_loop(candidates):
        return None
    undecided = [p for p, cs in candidates.items() if len(cs) > 1]
    if not undecided:
        return candidates
    pos = min(undecided, key=lambda p: len(candidates[p]))
    for shape in candidates[pos]:
        new_candidates = dict(candidates)
        new_candidates[pos] = [shape]
        if propagate(new_candidates, [pos] + [pos + d for d in DIRECTIONS if pos + d in new_candidates]):
            result = solve(new_candidates)
            if result is not None:
                return result
    return None

candidates = {pos: [c] if c in SHAPES else list(SHAPES) for pos, c in global_board.items() if c != '#'}
solution = solve(candidates)

for pos, cs in solution.items():
    global_board[pos] = cs[0]
print_board(global_board)

cost = 0
base_costs = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
printeds = [(pos, c) for pos, c in global_board.items() if c != '.' and c != '#']
for printed_pos, printed_c in printeds:
    base_cost = base_costs[printed_c]
    position_factor = (printed_pos.imag + 1) + 1000*(printed_pos.real)
    cost += base_cost * position_factor
print(int(cost))
