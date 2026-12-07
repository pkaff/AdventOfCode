input = [line.strip() for line in open("input.txt", "r").readlines()]
input = {line.split()[0]: ' '.join(line.split()[1:]) for line in input}

def resolve_loc(target):
    descr = input[target]
    if 'is at' in descr:
        x, y = descr.split('is at ')[1].split(',')
        return complex(x + '+' + y + 'j')
    if ' from ' in descr:
        _, dcoord, _, dependency = descr.split()
        dcoord = dcoord.split(',')
        dcoord = complex(dcoord[0] + dcoord[1] + 'j')
        dep_loc = resolve_loc(dependency)
        return dep_loc + dcoord
    if 'is between' in descr:
        d1, _, d2 = descr.split('is between ')[1].split()
        d1_loc = resolve_loc(d1)
        d2_loc = resolve_loc(d2)
        return (d1_loc + d2_loc)/2
res = resolve_loc('SHOVEL')
print(str(int(res.real)) + ',' + str(int(res.imag)))