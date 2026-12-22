import os

def read_lines_from_file(filepath):
    with open(os.path.join(os.path.dirname(__file__), "../inputs",filepath), 'r') as f:
        return [line.strip() for line in f.readlines()]

def part1(filepath):
    lines = read_lines_from_file(filepath)
    h = len(lines)
    w = len(lines[0])
    num_squares = 0

    for y in range(0, h-1):
        for x in range(0, w-1):
            if lines[y][x] == '#':
                for x1 in range(x+1, w):
                    d = x1 - x
                    if lines[y][x1] == '#' and y + d < h:
                        if lines[y+d][x] == '#' and lines[y+d][x1] == '#':
                            num_squares += 1

    return num_squares

def part2(filepath):
    lines = read_lines_from_file(filepath)
    h = len(lines)
    w = len(lines[0])
    trees = set()
    for y in range(0, h):
        for x in range(0, w):
            if lines[y][x] == '#':
                trees.add((x, y))
    num_trees = 0
    for x0,y0 in trees:
        # treat each tree as a potential top left. Find the right corner to the right and possibly down.
        for x1,y1 in trees:
            if x1 > x0 and y1 >= y0:
                dx = x1 -x0
                dy = y1 - y0

                x2 = x1 - dy
                y2 = y1 + dx

                x3 = x2 - dx
                y3 = y2 - dy

                if (x2, y2) in trees and (x3, y3) in trees:
                    num_trees += 1
    return num_trees

print(part1('day3.txt'))
print(part2('day3.txt'))
