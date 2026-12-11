ops = [op.strip() + ' else acc' if 'if' in op else op.strip() for op in open("input.txt", "r").readlines()]
acc = 2026
for op in ops:
    exec(op)
print(acc)