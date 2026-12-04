codes = [line.strip() for line in open("input.txt", "r").readlines()]
def test(code, pattern):
    for ix in range(len(code)):
        pattern_c = pattern[ix % len(pattern)]
        code_c = code[ix]
        if pattern_c != code_c and code_c != '?':
            if pattern_c == '?':
                pattern = pattern[:ix % len(pattern)] + code_c + pattern[ix % len(pattern) + 1:]
            else:
                return False, pattern
    return True, pattern
def find(code):
    for min_length in range(1, len(code) + 1):
        for start_ix in range(len(code) + 1 - min_length):
            found, pattern = test(code, code[start_ix:start_ix+min_length])
            if found:
                return pattern
    assert False, f"Couldn't find any matching pattern for {code}"
print(len(find(''.join(codes))))