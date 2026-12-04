codes = [line.strip() for line in open("input.txt", "r").readlines()]
def test(code, period):
    for start_ix in range(len(code)):
        # Each periodic position must contain exactly one unique char except '?'
        chars = set(code[start_ix::period])
        chars.discard('?')
        if len(chars) > 1:
            return False
    return True
def find(code):
    for min_length in range(1, len(code) + 1):
        if test(code, min_length):
            return min_length
    assert False, f"Couldn't find any matching pattern for {code}"
print(find(''.join(codes)))