directions = [1j, -1j, 1, -1]
board = {complex(x, y): c for y, row in enumerate(open("input.txt", "r").readlines()) for x, c in enumerate(row.strip())}

maxY = int(max(board.keys(), key=lambda coord: coord.imag).imag)
maxX = int(max(board.keys(), key=lambda coord: coord.real).real)

def print_board():
    s = ''
    for y in range(maxY + 1):
        for x in range(maxX + 1):
            s += board[complex(x,y)]
        s += "\n"
    print(s)

def get_connectable_dirs(pos):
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

def fill(pos):
    dirs = get_connectable_dirs(pos)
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
    for pos in [pos for pos, c in board.items() if c == '.']:
        printed_c = fill(pos)
        if printed_c != '':
            changed = True
    if not changed:
        break


cost = 0
base_costs = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}
printeds = [(pos, c) for pos, c in board.items() if c != '.' and c != '#']
for printed_pos, printed_c in printeds:
    base_cost = base_costs[printed_c]
    position_factor = (printed_pos.imag + 1) + 1000*(printed_pos.real)
    cost += base_cost * position_factor
print(int(cost))