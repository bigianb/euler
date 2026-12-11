import os

def read_lines_from_file(filepath):
    with open(os.path.join(os.path.dirname(__file__), "../inputs",filepath), 'r') as f:
        return [line.strip() for line in f.readlines()]

class Instruction:
    def __init__(self, line):
        parts = line.split('if')
        if (len(parts) > 1):
            self.if_op = parts[1].split()[1]
            self.if_val = int(parts[1].split()[2])
        else:
            self.if_op = None
            self.if_val = None
        parts = parts[0].split()
        self.is_add_op = parts[3] == '+'
        if self.is_add_op:
            self.op_val = int(parts[4])
        else:
            self.op_val = int(parts[2])


    def apply(self, acc):
        if self.if_op == '>':
            if acc <= self.if_val:
                return acc
        if self.if_op == '<':
            if acc >= self.if_val:
                return acc
        if self.is_add_op:
            return acc + self.op_val
        return self.op_val - acc

def part1(start, filename):
    instructions = [Instruction(line) for line in read_lines_from_file(filename)]
    acc = start
    for instruction in instructions:
        acc = instruction.apply(acc)
    return acc

print("Part 1 example : " + str(part1(2026, "day11_example.txt")))
print("Part 1: " + str(part1(2026, "day11.txt")))

# --------------------------------------------
# part2 - can't just search as there are about 100 if statements which would give 2^100 paths.
# instead, work backwards and track the ranges.

# Last 4 instructions of the example are, so consider what happens when we end at 2026.
#  acc = 4765 - acc if acc < 2382
#  acc = acc + -1 if acc < 2384
#  acc = 4769 - acc if acc < 2385
#  acc = acc + -359

# start range (2026, 2026)
#    acc = acc + -359
# range (2385, 2385)
#    acc = 4769 - acc if acc < 2385
# if acc enters as 2385, it passes though.
# How to get to 2385?  acc = 4769 - acc if acc < 2385, so acc must be 2384.
# range = (2384, 2385)
#     (2384, 2385) = acc + -1 if acc < 2384
#     clearly the if cannot be taken because if it was the answer would be out of range.
#      (2384, 2385) = 4765 - acc if acc < 2382
#                     (2380, 2381) (2384, 2385)

def coalesce(ranges):
    # little helper function to merge a set of ranges into a set of ordered non-overlapping ranges.
    ranges = sorted(ranges, key=lambda r: r[0])
    new_ranges = []
    for r in ranges:
        if len(new_ranges) == 0:
            new_ranges.append(r)
        else:
            last_range = new_ranges[-1]
            if r[0] <= last_range[1] + 1:
                new_ranges[-1] = (last_range[0], max(last_range[1], r[1]))
            else:
                new_ranges.append(r)
    return new_ranges

def sum_ranges(ranges):
    # Returns the total number of elements in the ranges.
    # Assumes not overlap but coalesce takes care of that.
    total = 0
    for r in ranges:
        total += r[1] - r[0] + 1
    return total

def intersect(r1, r2):
    # Returns the intersection of two ranges, or None if they don't intersect.
    start = max(r1[0], r2[0])
    end = min(r1[1], r2[1])
    return (start, end) if start <= end else None

# What possible range of inputs could trigger the true condition.
def condition_range(if_op, if_val):
    if if_op == '>':
        return (if_val + 1, None)
    if if_op == '<':
        return (None, if_val - 1)
    return (None, None)

# What possible range of inputs could trigger the false condition.
def complement_range(if_op, if_val):
    if if_op == '>':
        return (None, if_val)
    if if_op == '<':
        return (if_val, None)
    return None

def part2(filename):
    instructions = [Instruction(line) for line in read_lines_from_file(filename)]
    ranges = [(2026, 2026)]
    for instruction in reversed(instructions):
        new_ranges = []
        for r in ranges:
            # candidate is the input range that would produce the output range r if there was no if condition.
            if instruction.is_add_op:
                candidate = (r[0] - instruction.op_val, r[1] - instruction.op_val)
            else:
                candidate = (instruction.op_val - r[1], instruction.op_val - r[0])

            if instruction.if_op is None:
                # Yay, happy path
                new_ranges.append(candidate)
                continue

            true_start, true_end = condition_range(instruction.if_op, instruction.if_val)
            true_pre_range = intersect(candidate, (
                -float('inf') if true_start is None else true_start,
                float('inf') if true_end is None else true_end,
            ))
            if true_pre_range is not None:
                new_ranges.append(true_pre_range)

            false_start, false_end = complement_range(instruction.if_op, instruction.if_val)
            false_pre_range = intersect(r, (
                -float('inf') if false_start is None else false_start,
                float('inf') if false_end is None else false_end,
            ))
            if false_pre_range is not None:
                new_ranges.append(false_pre_range)
        ranges = coalesce(new_ranges)
    print(f"Part 2: {sum_ranges(ranges)}")

part2("day11_example.txt")
part2("day11.txt")