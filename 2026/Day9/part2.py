directions = [1j, -1j, 1, -1]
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

def get_connectable_dirs(board, pos):
    dirs = []
    for d in directions:
        neighbor_pos = pos + d
        if neighbor_pos not in board:
            continue

        neighbor_c = board[neighbor_pos]
        if neighbor_c == '.':
            dirs.append((d, neighbor_c))
        elif neighbor_c == '|' and d.real == 0:
            dirs.append((d, neighbor_c))
        elif neighbor_c == '-' and d.imag == 0:
            dirs.append((d, neighbor_c))
        elif neighbor_c == '7' and d in [1, -1j]:
            dirs.append((d, neighbor_c))
        elif neighbor_c == 'F' and d in [-1, -1j]:
            dirs.append((d, neighbor_c))
        elif neighbor_c == 'J' and d in [1, 1j]:
            dirs.append((d, neighbor_c))
        elif neighbor_c == 'L' and d in [-1, 1j]:
            dirs.append((d, neighbor_c))

    return dirs

def fill(board, pos):
    dirs = get_connectable_dirs(board, pos)
    if len(dirs) < 2:
        return ''

    if len(dirs) > 2:
        dirs = [(d, c) for d, c in dirs if c != '.']

    if len(dirs) != 2:
        return ''

    printed_c = ''
    if all(d.real == 0 for d, _ in dirs):
        printed_c = '|'
    elif all(d.imag == 0 for d, _ in dirs):
        printed_c = '-'
    elif set(map(lambda t: t[0], dirs)) == {1, 1j}:
        printed_c = 'F'
    elif set(map(lambda t: t[0], dirs)) == {1, -1j}:
        printed_c = 'L'
    elif set(map(lambda t: t[0], dirs)) == {-1, -1j}:
        printed_c = 'J'
    elif set(map(lambda t: t[0], dirs)) == {-1, 1j}:
        printed_c = '7'
    else:
        assert False
    board[pos] = printed_c
    return printed_c

while True:
    changed = False
    for pos in [pos for pos, c in global_board.items() if c == '.']:
        printed_c = fill(global_board, pos)
        if printed_c != '':
            changed = True
    if not changed:
        break

def consistent_c(c1, c2, dir):
    if c1 == '.' or c2 == '.':
        return True
    if c1 == 'J'

def consistent(board, pos, c):
    dirs = get_connectable_dirs(board, pos)
    for dir, neighbor in dirs:

def DFS(inner_board, visited, prev_pos, pos):
    cur_c = inner_board[pos]
    prev_c = inner_board[prev_pos]
    prev_dir = pos - prev_pos
    potential_shapes = ['|', '7', 'F', 'J']
    if prev_dir == 1:
        potential_shapes.remove('|')
        potential_shapes.remove('F')
    elif prev_dir == -1:
        potential_shapes.remove('|')
        potential_shapes.remove('J')
    elif prev_dir == 1j:
        potential_shapes.remove('-')
        potential_shapes.remove('F')
    elif prev_dir == -1j:
        potential_shapes.remove('-')
        potential_shapes.remove('J')
    for new_shape in potential_shapes:
        inner_board[pos] = new_shape
        for d, neighbor in get_connectable_dirs(pos):
            if neighbor not in visited:
                
        DFS(dict(inner_board), pos, )
    if cur_c == '.':
        for d, neighbor in get_connectable_dirs(pos):

        for new_c in ['|', 'J', 'F', 'L']:
            if consistent(inner_board, pos, new_c):
                inner_board[pos] = new_c



board = DFS(dict(global_board), 0)

cost = 0
base_costs = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
printeds = [(pos, c) for pos, c in board.items() if c != '.' and c != '#']
for printed_pos, printed_c in printeds:
    base_cost = base_costs[printed_c]
    position_factor = (printed_pos.imag + 1) + 1000*(printed_pos.real)
    cost += base_cost * position_factor
print(int(cost))