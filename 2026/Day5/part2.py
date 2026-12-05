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

def press_button(s, button):
    if '->' in button:
        a, b = button.split('->')
        res = replace(s, a[1:], b[:-1])
    elif '*' in button:
        res = mul(s, button[2:-1])
    elif '/' in button:
        res = div(s, button[2:-1])
    elif 'oct' in button:
        res = to_oct(s)
    elif 'bksp' in button:
        res = bksp(s)
    else:
        res = append(s, button[1:-1])
    return res if len(res) <= 4 else s

nums = set()
nums.add('0')
frontier = ['0']

while len(frontier) >= 1:
    s = frontier.pop(0)
    new_strings = [press_button(s, button) for button in buttons]

    new_strings = [s for s in new_strings if s not in nums]
    assert all(len(s) <= 4 for s in new_strings)
    nums |= {s for s in new_strings}
    frontier += new_strings

print(sum([int(n) for n in nums]))
