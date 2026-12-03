grid = [line.strip() for line in open("input.txt", "r").readlines()]
maxX = len(grid[0]) - 1
maxY = len(grid) - 1
forest = {(x, y) for y, line in enumerate(grid) for x, c in enumerate(line) if c == '#'}
count = 0
for x, y in forest:
    if (x, y) in forest:
        for k in range(1, maxX + 1):
            brX = x + k
            brY = y + k
            if (brX, brY) in forest and (x, brY) in forest and (brX, y) in forest:
                count += 1
print(count)
