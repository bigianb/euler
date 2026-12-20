import os
from collections import deque

def read_lines_from_file(filepath):
    with open(os.path.join(os.path.dirname(__file__), "../inputs",filepath), 'r') as f:
        return [line.strip() for line in f.readlines()]

def read_regions(filepath):
    lines = read_lines_from_file(filepath)
    regions = []
    region = []
    for line in lines:
        if not line:
            regions.append(region)
            region = []
        else:
            region.append(line)
    regions.append(region)
    return regions

def find(region, char):
    results = []
    y=0
    for line in region:
        for x in range (0, len(line)):
            if line[x] == char:
                results.append((x, y))
        y += 1
    return results

def bfs(region, start, dest_char):
    nodes = deque()
    visited = set()

    # queue of nodes to visit and the number of steps taken so far
    nodes.append((start, 0))
    
    while len(nodes) > 0:
        this_node, this_dist = nodes.popleft()
        visited.add(this_node)
        for dir in [[1, 0], [0, 1], [-1, 0], [0, -1]]:
            next_node = (this_node[0] + dir[0], this_node[1] + dir[1])
            next_char = region[next_node[1]][next_node[0]]
            if next_char == dest_char:
                return this_dist+1
            if next_char == '.':
                if next_node not in visited:
                    nodes.append((next_node, this_dist+1))
    raise Exception("Couldn't find the dest")


def part1(filepath):
    regions = read_regions(filepath)
    #print(f"Read {len(regions)} regions")
    total = 1
    for region in regions:
        starts = find(region, '@')
        #print(starts)
        total_dist = 0
        for start in starts:
            dist = bfs(region, start, 'S')
            #print(dist)
            total_dist += dist
        total *= total_dist
    return total

print (part1("day10_example.txt"))
print (part1("day10.txt"))
