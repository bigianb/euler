import os
from collections import Counter

def read_lines_from_file(filepath):
    with open(os.path.join(os.path.dirname(__file__), "../inputs",filepath), 'r') as f:
        return [int(line.strip()) for line in f.readlines()]


vals = read_lines_from_file('day1.txt')
table = Counter(vals)
freq_list = sorted(table.items(), key=lambda item: item[1])
tvals = freq_list[-3:]
print(tvals)
print(tvals[0][0] * tvals[1][0] * tvals[2][0])

tvals = freq_list[:3]
print(tvals)
print(tvals[0][0] * tvals[1][0] * tvals[2][0])