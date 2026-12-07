from collections import defaultdict

input = [line.strip() for line in open("input.txt", "r").readlines()]
lines_to_resolve = input[:]
input = {line.split()[0]: ' '.join(line.split()[1:]) for line in input}

resolved_coords = {}
for target, descr in input.items():
    print(descr)
    if 'is at' in descr:
        x, y = descr.split('is at ')[1].split(',')
        resolved_coords[target] = complex(x + '+' + y + 'j')
        print(target + ' ' + descr)
        lines_to_resolve.remove(target + ' ' + descr)

def parse_nodes_from_line(line):
    if 'from' in line:
        words = line.split()
        return [words[0], words[-1]]
    if 'between' in line:
        mid, _, _, left, _, right = line.split()
        return [left, mid, right]
    assert False, line

def descr_for_unresolved(unresolved, line):
    if 'from' in line:
        splits = descr.split()
        n1 = splits[0]
        descr = ' '.join(splits[1:-1])
        n2 = splits[-1]
        if unresolved == n1:
            return f'{descr} {n2}'
        elif unresolved == n2:
            return f'{descr} {n1}'
    if 'between' in descr:
        mid, _, _, left, _, right = descr.split()
        if unresolved == mid:
            return f'is between {left} and {right}'
        if unresolved == left:
            return f'is before {mid} and {right}'
        if unresolved == right:
            return f'is after {left} and {mid}'
    assert False

while len(lines_to_resolve) > 0:
    line = lines_to_resolve.pop(0)
    nodes = parse_nodes_from_line(line)
    print(nodes)
    unresolved_nodes = [unresolved for unresolved in nodes if unresolved not in resolved_coords]
    if len(unresolved_nodes) > 1:
        lines_to_resolve.append(line)
        continue
    descr = descr_for_unresolved(unresolved_nodes[0])
    if ' from ' in descr:
        _, dcoord, _, dependency = descr.split()
        dcoord = dcoord.split(',')
        dcoord = complex(dcoord[0] + dcoord[1] + 'j')
        dep_loc = resolved_coords[dependency]
        resolved_coords[target] = dep_loc + dcoord
    if 'is between' in descr:
        left, _, right = descr.split('is between ')[1].split()
        left_loc = resolved_coords[left]
        right_loc = resolved_coords[right]
        resolved_coords[target] = (left_loc + right_loc)/2
    if 'is after' in descr:
        left, _, mid = descr.split('is after ')[1].split()
        left_loc = resolved_coords[left]
        mid_loc = resolved_coords[mid]
        resolved_coords[target] = mid_loc + (mid_loc - left_loc)
    if 'is before' in descr:
        mid, _, right = descr.split('is before ')[1].split()
        mid_loc = resolved_coords[mid]
        right_loc = resolved_coords[right]
        resolved_coords[target] = mid_loc - (right_loc - mid_loc)
res = resolved_coords['X']
print(str(int(res.real)) + ',' + str(int(res.imag)))