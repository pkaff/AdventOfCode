from itertools import product
buttons = open("input.txt", "r").read().strip().split()
def to_oct(n):
    return oct(int(n))[2:]
def bksp(n):
    return n[:-1] if len(n) > 1 else '0'
def replace(n, d_from, d_to):
    return str(int(n.replace(d_from, d_to)))
def append(n, a):
    return str(int(n + a))
def mul(n, a):
    return str(int(n)*int(a))
def div(n, a):
    return str(int(n)//int(a))

nums = set()
permuts = [p for k in range(1, 4) for p in product(buttons, repeat=k)]
for pressed in permuts:
    s = '0'
    for button in pressed:
        if '->' in button:
            a, b = button.split('->')
            s = replace(s, a[1:], b[:-1])
        elif '*' in button:
            s = mul(s, button[2:-1])
        elif '/' in button:
            s = div(s, button[2:-1])
        elif 'oct' in button:
            s = to_oct(s)
        elif 'bksp' in button:
            s = bksp(s)
        else:
            s = append(s, button[1:-1])
    nums.add(int(s))
print(sum(nums))
