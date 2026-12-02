from collections import Counter
program = Counter(open("input.txt", "r").read().strip())
waypoints = 'oygbvr'
color_index = { c: i for i, c in enumerate(waypoints) }
distance = 0
cur = 'r'
for nxt in reversed(waypoints):
    if nxt in program:
        distance += program[cur] * 6
        distance += (color_index[nxt] - color_index[cur]) % len(waypoints)
        program[nxt] -= 1
        program[cur] = 0
        cur = nxt
distance += program[cur] * 6
print(distance)