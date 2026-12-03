grid = [line.strip() for line in open("input.txt", "r").readlines()]
maxX = len(grid[0]) - 1
maxY = len(grid) - 1
forest = {(x, y) for y, line in enumerate(grid) for x, c in enumerate(line) if c == '#'}

squares = set()
for x in range(maxX + 1):
    for y in range(maxY + 1):
        c1 = (x, y)
        for k in range(1, maxX + 1):
            brX = x + k
            brY = y + k
            c1 = (x, y)
            c2 = (brX, y)
            c3 = (brX, brY)
            c4 = (x, brY)
            if c1 in forest and c2 in forest and c3 in forest and c4 in forest:
                squares.add(tuple(sorted([c1, c2, c3, c4])))
            for rot in range(1, k):
                cr1 = (x + rot, y)
                cr2 = (brX, y + rot)
                cr3 = (brX - rot, brY)
                cr4 = (x, brY - rot)
                if cr1 in forest and cr2 in forest and cr3 in forest and cr4 in forest:
                    squares.add(tuple(sorted([cr1, cr2, cr3, cr4])))
print(len(squares))
