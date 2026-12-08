seed, start, length = [line.strip().split(': ')[1] for line in open("input.txt", "r").readlines()]
start = int(start)
length = int(length)
for i in range(1, 60):
    pos = i - 1
    n_letters = i
    seed += seed[i - 1:i - 1 + i][::-1]
    if len(seed) >= start + length:
        break
print(seed[start - 1:start - 1 + length])