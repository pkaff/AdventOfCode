from collections import Counter
import heapq
from functools import reduce
from operator import mul
lst = list(map(int, open("input.txt", "r").readlines()))
print(reduce(mul, [t[0] for t in heapq.nsmallest(3, Counter(lst).items(), key=lambda t:t[1])]))