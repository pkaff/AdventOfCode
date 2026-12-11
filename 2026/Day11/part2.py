INF = float('inf')
ops = [op.strip().split(' = ')[1] for op in open("input.txt", "r").readlines()]

def parse(op):
    expr, _, cond = op.partition(' if ')
    a, op, b = expr.split()
    if a == 'acc': # acc + k
        sign = 1
        term = int(b)
    else: # k - acc
        sign = -1
        term = int(a)
    if cond:
        _, op, n = cond.split()
        n = int(n)
        region = (-INF, n - 1) if op == '<' else (n + 1, INF)
    else:
        region = (-INF, INF)
    return sign, term, region

def merge(intervals):
    intervals = sorted(intervals)
    res = []
    for lo, hi in intervals:
        if res and lo <= res[-1][1] + 1:
            res[-1] = (res[-1][0], max(res[-1][1], hi))
        else:
            res.append((lo, hi))
    return res

def get_intersections(intervals, regions):
    return [(max(x[0], y[0]), min(x[1], y[1])) for x in intervals for y in regions if max(x[0], y[0]) <= min(x[1], y[1])]

def intervals_from_op(intervals, sign, term, region):
    lo, hi = region
    outside_regions = []
    if lo > -INF:
        outside_regions.append((-INF, lo - 1))
    if hi < INF:
        outside_regions.append((hi + 1, INF))
    intersections = get_intersections(intervals, outside_regions)
    slided_intervals = []

    for start, stop in intervals:
        start = sign * (start - term)
        stop = sign * (stop - term)
        slided_intervals.append((min(start, stop), max(start, stop)))
    intersections += get_intersections(slided_intervals, [(lo, hi)])
    return merge(intersections)

intervals = [(2026, 2026)]
for op in reversed(ops):
    parsed_intervals = parse(op)
    intervals = intervals_from_op(intervals, *parsed_intervals)
print(sum(int(stop - start) + 1 for start, stop in intervals))