import functools
import math
seed, start, length = [line.strip().split(': ')[1] for line in open("input.txt", "r").readlines()]
start = int(start) + 100000000000000
length = int(length)
def gen_start_n(ix):
    #1,2,3,4,5,6...
    #1,2,2,3,3,3...
    return math.ceil((2*ix+1/4)**0.5-0.5)
@functools.cache
def get_char(n):
    ix = n - 1
    if ix < len(seed):
        return seed[ix]
    else:
        outside_n = n - len(seed)
        start_n = gen_start_n(outside_n)
        # f_n = f_{n-1}+n
        # 1, 3, 6, 10, 15,...
        offset = start_n * (start_n + 1)//2 - outside_n
        return get_char(start_n + offset)
print(''.join([get_char(n) for n in range(start, start + length)]))