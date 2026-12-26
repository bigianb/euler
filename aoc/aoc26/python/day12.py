import os
from dataclasses import dataclass
from functools import lru_cache
from collections import deque
import heapq

def read_lines_from_file(filepath):
    with open(os.path.join(os.path.dirname(__file__), "../inputs",filepath), 'r') as f:
        return [line.strip() for line in f.readlines()]

def read_rooms(filepath):
    lines = read_lines_from_file(filepath)
    state = 'NAME'
    recursive_rooms = {}
    mundane_rooms = {}
    for line in lines:
        match state:
            case 'NAME':
                if len(line) > 0:
                    room_name = line.split()[1][1]
                    recursive_rooms[room_name] = []
                    mundane_rooms[room_name] = []
                    state = 'PRE-RECURSIVE'
                
            case 'PRE-RECURSIVE':
                # expect a single blank line
                state = 'RECURSIVE'
                
            case 'RECURSIVE':
                if len(line) == 0:
                    state = 'MUNDANE'
                else:
                    recursive_rooms[room_name].append(line)
                
            case 'MUNDANE':
                if len(line) == 0:
                    state = 'NAME'
                else:
                    mundane_rooms[room_name].append(line)
                

    return recursive_rooms, mundane_rooms


@dataclass(frozen=True)
class Pos:
    x: int
    y: int
    def __add__(self, other):
        return Pos(self.x + other.x, self.y + other.y)
    
    def __lt__(self, other):
        return (self.x, self.y) < (other.x, other.y)
    
    def __eq__(self, other):
        return (self.x, self.y) == (other.x, other.y)
    
    def get_neighbours(self, n):
        for delta in (Pos(0, 1), Pos(0, -1), Pos(1, 0), Pos(-1, 0)):
            neighbour = self + delta
            if neighbour.is_inbounds(n):
                yield neighbour
    def is_inbounds(self, n):
        return 0 <= self.x < n and 0 <= self.y < n


def get_mundane_distance(memo, mundane_rooms, room, start, goal):
    memo_key = (room, start, goal)
    if memo_key in memo:
        return memo[memo_key]
    
    q = deque()
    q.append(start)
    dist = {start: 0}
    while q:
        current = q.popleft()
        for neighbour in current.get_neighbours(len(mundane_rooms['T'][0])):
            if neighbour in dist:
                continue
            if mundane_rooms[room][neighbour.y][neighbour.x] == '#':
                continue
            dist[neighbour] = dist[current] + 1
            if neighbour == goal:
                memo[memo_key] = dist[neighbour]
                return dist[neighbour]
            q.append(neighbour)
    memo[memo_key] = None
    return None

def get_border_distance(recursive_rooms, mundane_rooms, room, DOORS, start, goal, recursive_depth, mundane_memo = {}, memo = {}):
    
    memo_key = (room, start, goal, recursive_depth)
    if memo_key in memo:
        return memo[memo_key]
    
    # for a given room, starting on the border, ending on another border
    # find the shortest path
    LEFT, RIGHT, UP, DOWN = DOORS
    if start == goal:
        return 0
    if recursive_depth == 0:
        return get_mundane_distance(mundane_memo, mundane_rooms, room, start, goal)
    # dijkstra
    dim = len(mundane_rooms['T'][0])
    dist = {}
    q = []
    dist[(start, start)] = 0
    heapq.heappush(q, (0, (start, start)))
    while q:
        d, current = heapq.heappop(q)
        current_pos, current_sub_pos = current
        if d > dist[current]:
            continue
        # goal check
        if current == (goal, goal):
            memo[memo_key] = dist[current]
            return dist[current]
        
        # check for moving to neighbour pos
        match current_sub_pos.x, current_sub_pos.y:
            case LEFT.x, LEFT.y:
                neighbour_pos = current_pos + Pos(-1, 0)
                neighbour_sub_pos = RIGHT

            case RIGHT.x, RIGHT.y:
                neighbour_pos = current_pos + Pos(1, 0)
                neighbour_sub_pos = LEFT

            case UP.x, UP.y:
                neighbour_pos = current_pos + Pos(0, -1)
                neighbour_sub_pos = DOWN

            case DOWN.x, DOWN.y:
                neighbour_pos = current_pos + Pos(0, 1)
                neighbour_sub_pos = UP

        neighbour = (neighbour_pos, neighbour_sub_pos)
        neighbour_dist = dist[current] + 1
        if neighbour_pos.is_inbounds(dim) and (neighbour not in dist or neighbour_dist < dist[neighbour]):
            dist[neighbour] = neighbour_dist
            heapq.heappush(q, (neighbour_dist, neighbour))
        # check for moving within subroom
        for neighbour_sub_pos in DOORS:
            traversal_dist = get_border_distance(recursive_rooms, mundane_rooms, recursive_rooms[room][current_pos.y][current_pos.x], DOORS, current_sub_pos, neighbour_sub_pos, recursive_depth-1, mundane_memo, memo)
            if traversal_dist is None:
                continue
            neighbour = (current_pos, neighbour_sub_pos)
            neighbour_dist = dist[current] + traversal_dist
            if neighbour not in dist or neighbour_dist < dist[neighbour]:
                dist[neighbour] = neighbour_dist
                heapq.heappush(q, (neighbour_dist, neighbour))
    memo[memo_key] = None
    return None

def part1(filepath):
    recursive_rooms, mundane_rooms = read_rooms(filepath)

    # Doors are in the middle of each edge.
    n = len(mundane_rooms['T'][0])
    LEFT = Pos(0, n//2)
    RIGHT = Pos(n - 1, n//2)
    UP = Pos(n//2, 0)
    DOWN = Pos(n//2, n - 1)
    DOORS = (LEFT, RIGHT, UP, DOWN)

    print(get_border_distance(recursive_rooms, mundane_rooms, 'T', DOORS, LEFT, RIGHT, 9))

part1('day12_example.txt')
part1('day12.txt')