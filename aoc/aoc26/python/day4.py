import os

def read_lines_from_file(filepath):
    with open(os.path.join(os.path.dirname(__file__), filepath), 'r') as f:
        return [line.strip() for line in f.readlines()]

example1_lines = read_lines_from_file('../inputs/day4_example.txt')
input_lines = read_lines_from_file('../inputs/day4.txt')

def replacePlaceholder(candidate, ix, c):
    s = ""
    for i in range(0, len(candidate)):
        if i == ix:
            s += c
        else:
            s += candidate[i]
    return s

# return true if the candidate matches the barcode
def test_match(candidate, barcode):
    lc = len(candidate)
    for i in range(0, len(barcode)):
        c = candidate[i % lc]
        b = barcode[i]
        if (b != '?' and c != b):
            if c == '?':
                candidate = replacePlaceholder(candidate, i % lc, b)
            else:
                return False
    return True

def find_match(barcode):
    candidate = ""

    for i in range(0, len(barcode)):
        candidate += barcode[i]
        if test_match(candidate, barcode):
            break
    return candidate

total = 0
for barcode in example1_lines:
    total += len(find_match(barcode))
print(total)

total = 0
for barcode in input_lines:
    total += len(find_match(barcode))
print(total)

# part 2
full_input = "".join(input_lines)
print(len(find_match(full_input)))
