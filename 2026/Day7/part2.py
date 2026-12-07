from z3 import *
input = [line.strip() for line in open("input.txt", "r").readlines()]
lines_to_resolve = input[:]

def parse_nodes_from_line(line):
    if 'is at' in line:
        target = line.split(' is at ')[0]
        return [target]
    if 'from' in line:
        words = line.split()
        return [words[0], words[-1]]
    if 'between' in line:
        mid, _, _, left, _, right = line.split()
        return [left, mid, right]
    assert False, line

z3_nodes = {}
unique_nodes = set()
for line in input:
    nodes = parse_nodes_from_line(line)
    unique_nodes.update(nodes)
for node in unique_nodes:
    z3_nodes[node] = (Real(f'{node}_x'), Real(f'{node}_y'))

solver = Solver()

for line in input:
    if 'is at' in line:
        target, coord = line.split(' is at ')
        coord = list(map(int, coord.split(',')))
        solver.add(z3_nodes[target][0] == coord[0])
        solver.add(z3_nodes[target][1] == coord[1])
    if ' from ' in line:
        target, _, dcoord, _, dependency = line.split()
        dcoord = list(map(int, dcoord.split(',')))
        solver.add(z3_nodes[target][0] == z3_nodes[dependency][0] + dcoord[0])
        solver.add(z3_nodes[target][1] == z3_nodes[dependency][1] + dcoord[1])
    if 'is between' in line:
        target, _, _, left, _, right = line.split()
        solver.add(z3_nodes[target][0] == (z3_nodes[left][0] + z3_nodes[right][0])/2)
        solver.add(z3_nodes[target][1] == (z3_nodes[left][1] + z3_nodes[right][1])/2)
solver.check()
model = solver.model()
resx = model.eval(z3_nodes['X'][0])
resy = model.eval(z3_nodes['X'][1])
print(f'{resx},{resy}')
