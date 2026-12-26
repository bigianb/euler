import os
from collections import deque
import heapq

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

# part 2 ----------------

# uae A-star and use the minimum distace to the goal as a heuristic
# To do that efficiently use BFS to find the minimum distance from any point.

# Full BFS - so don't stop when you find the goal.
def bfs_full(region, start):
    nodes = deque()

    # store visited as a dict with the distance to the goal as the value.
    visited = {}

    # queue of nodes to visit and the number of steps taken so far
    nodes.append((start, 0))
    
    while len(nodes) > 0:
        this_node, this_dist = nodes.popleft()
        visited[this_node] = this_dist
        for dir in [[1, 0], [0, 1], [-1, 0], [0, -1]]:
            next_node = (this_node[0] + dir[0], this_node[1] + dir[1])
            next_char = region[next_node[1]][next_node[0]]
            if next_char in '.S@':
                if next_node not in visited:
                    nodes.append((next_node, this_dist+1))
    return visited

# minimum distance to the shelter is the distance of the furthest robot its shelter
def heuristic(robot_positions, all_dists):
    min_dist_to_shelter = 0
    for robot in robot_positions:
        dist = all_dists[robot]
        if dist > min_dist_to_shelter:
            min_dist_to_shelter = dist
    return min_dist_to_shelter

# This makes a string we can use as a key in a dict or a set.
def pos_to_str(coords):
    s = ""
    for c in coords:
        s += '('
        s += str(c[0])
        s += ','
        s += str(c[1])
        s += ')'
    return s

def move_robots(region, current, dir):
    next = []
    for r in current:
        r_next_potential = (r[0] + dir[0], r[1] + dir[1])
        potental_char = region[r_next_potential[1]][r_next_potential[0]]
        okay_move = potental_char in '.S@'
        r_next = r_next_potential if okay_move else r
        next.append(r_next)
    return next


def a_star(region, start, shelters, all_dists):
    open_heap: list[tuple[int, int, tuple[int, int]]] = []
    entry = 0   # tie-breaker when 2 nodes have the same f-score
    heapq.heappush(open_heap, (heuristic(start, all_dists), entry, start))

    g_score = {pos_to_str(start): 0}
    visited = set()

    directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

    while open_heap:
        cur_f_score, _, current = heapq.heappop(open_heap)

        str_current = pos_to_str(current)

        if str_current in visited:
            continue
        if heuristic(current, all_dists) == 0:
            return cur_f_score

        visited.add(str_current)

        for dir in directions:
            neighbour = move_robots(region, current, dir)
            str_neighbour = pos_to_str(neighbour)
            if str_neighbour in visited:
                # Already been here (also covers the case where no robot could move)
                continue

            # g is the actual number of steps from the start to the current
            # f is the combined priority score used to order the open set. open nodes with lowest f are explored first.
            # F is estimated as the cost to paid so far to get to a node plus the heuristic which is the lowest possible
            # cost to get to the goal from here.
            tentative_g = g_score[str_current] + 1
            if tentative_g < g_score.get(str_neighbour, float("inf")):
                g_score[str_neighbour] = tentative_g
                entry += 1
                f_score = tentative_g + heuristic(neighbour, all_dists)
                heapq.heappush(open_heap, (f_score, entry, neighbour))

    return None

def part2(filepath):
    regions = read_regions(filepath)
    total = 1
    for region in regions:
        robots = find(region, '@')
        shelters = find(region, 'S')
        all_dists = {}
        for shelter in shelters:
            dists = bfs_full(region, shelter)
            all_dists.update(dists)
        min_dist = a_star(region, robots, shelters, all_dists)
        total *= min_dist
    return total

# in this example, the minum distance for each region are 21, 16, 34
# expect then to print 21 * 16 * 34 = 11424
print (part2("day10_example.txt"))
print (part2("day10.txt"))
