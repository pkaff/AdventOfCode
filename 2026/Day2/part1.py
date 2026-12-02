program = 'r' + open("input.txt", "r").read().strip()
waypoints = 'roygbv'
color_index = { c: i for i, c in enumerate(waypoints) }
distance = 0
for cur, nxt in zip(program[:-1], program[1:]):
    dst = (color_index[nxt] - color_index[cur]) % len(waypoints)
    if dst == 0:
        dst = 6
    distance += dst
print(distance)