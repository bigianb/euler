import os



def read_lines_from_file(filepath):
    with open(os.path.join(os.path.dirname(__file__), filepath), 'r') as f:
        return [line.strip() for line in f.readlines()]

def build_grid_from_lines(lines):
    grid = []
    for line in lines:
        grid.append([l for l in line])
    return grid

class Direction:
    NORTH = 0
    SOUTH = 1
    EAST = 2
    WEST = 3

def get_neighbours(grid, x, y):
    neighbours = [None, None, None, None]
    width = len(grid[0])
    height = len(grid)
    if y > 0:
        neighbours[Direction.NORTH] = grid[y-1][x]
    if x > 0:
        neighbours[Direction.WEST] = grid[y][x-1]
    if y < height - 1:
        neighbours[Direction.SOUTH] = grid[y+1][x]
    if x < width - 1:
        neighbours[Direction.EAST] = grid[y][x+1]
    return neighbours

"""
    # is an obstruction; no traces can pass through this tile.
    . is a damaged trace. 
    | is a vertical trace. It connects to the tiles above and below it.
    - is a horizontal trace. It connects to its left and right.
    The last four types of tiles are all corner-shaped traces:
    F connects to the tile below it and the tile to the right.
    7 connects to the tile below it and the tile to the left.
    L connects to the tile above it and the tile to the right.
    J connects to the tile above it and the tile to the left.
"""

# what is possible given the bit pattern NORTH SOUTH EAST WEST where 1 means you can connect to it.
possibilities = [
    [],                 # 0, nothing possible
    [],                 # only west, not possible
    [],                 # only east
    ['-'],              # 0011, east, west
    [],                 # 0100 south only
    ['7'],              # 0101 south, west
    ['F'],              # 0110 south, east
    ['F', '7', '-'],    # 0111 south, east, west
    [],                 # 1000 north
    ['J'],              # 1001 north, west
    ['L'],              # 1010 north, east
    ['L', 'J', '-'],    # 1011 north, east, west
    ['|'],              # 1100 north, south
    ['|', 'J', '7'],    # 1101 north, south, west
    ['|', 'L', 'F'],    # 1110 north, south, east
    ['|', '-', 'L', 'F', 'J', '7'],  # 1111
]

TILE_MASKS = {
    '|': 12,  # north, south
    '-': 3,   # east, west
    'F': 6,   # south, east
    '7': 5,   # south, west
    'L': 10,  # north, east
    'J': 9,   # north, west
}

def deduce_possible_values(neighbours, from_dir = None):
    """
    Given the neighbours, values can this cell possibly hold
    """
    lookup = 0
    # could do this via a lookup table too
    bits = 0
    if neighbours[Direction.NORTH] == '|'or neighbours[Direction.NORTH] == 'F' or neighbours[Direction.NORTH] == '7':
        lookup += 8
        bits += 1
    if neighbours[Direction.SOUTH] == '|' or neighbours[Direction.SOUTH] == 'J' or neighbours[Direction.SOUTH] == 'L':
        lookup += 4
        bits += 1
    if neighbours[Direction.EAST] == '-' or neighbours[Direction.EAST] == 'J' or neighbours[Direction.EAST] == '7':
        lookup += 2
        bits += 1
    if neighbours[Direction.WEST] == '-' or neighbours[Direction.WEST] == 'F' or neighbours[Direction.WEST] == 'L':
        lookup += 1
        bits += 1

    required_connections = lookup
    if bits < 2:
        # if we have 2 directions there can only be one possibility
        # if there are less than 2, add in the wild cards.
        if neighbours[Direction.NORTH] == '.':
            lookup |= 8
        if neighbours[Direction.SOUTH] == '.':
            lookup |= 4
        if neighbours[Direction.EAST] == '.':
            lookup |= 2
        if neighbours[Direction.WEST] == '.':
            lookup |= 1

    p = [
        tile for tile in possibilities[lookup]
        if TILE_MASKS[tile] & required_connections == required_connections
    ]
    if from_dir == Direction.NORTH:
        # coming from the north, so only allow possibilities with North
        p = [x for x in p if x in {'|', 'L', 'J'}]
    if from_dir == Direction.SOUTH:
        p = [x for x in p if x in {'|', 'F', '7'}]
    if from_dir == Direction.EAST:
        p = [x for x in p if x in {'-', 'L', 'F'}]
    if from_dir == Direction.WEST:
        p = [x for x in p if x in {'-', 'J', '7'}]
    return p.copy()

def simple_populate_grid(grid):
    any_change = False
    grid_changed = True
    width = len(grid[0])
    height = len(grid)
    while grid_changed:
        grid_changed = False
        for y in range(0, height):
            for x in range(0, width):
                if grid[y][x] == '.':
                    neighbours = get_neighbours(grid, x, y)
                    deduced_values = deduce_possible_values(neighbours)
                    if len(deduced_values) == 1:
                        grid[y][x] = deduced_values[0]
                        grid_changed = True
                        any_change = True
    return any_change

def num_els(grid, char):
    count = 0
    for row in grid:
        for char in row:
            if char == '#':
                count += 1
    return count

# NORTH, SOUTH, EAST, WEST
TILE_EXITS = [['|', 'F', '7'], ['|', 'J', 'L'], ['-', '7', 'J'],['-', 'F', 'L']]

EXITS = {
    '|': [Direction.NORTH, Direction.SOUTH],
    '-': [Direction.EAST, Direction.WEST],
    'F': [Direction.SOUTH, Direction.EAST],
    '7': [Direction.SOUTH, Direction.WEST],
    'L': [Direction.NORTH, Direction.EAST],
    'J': [Direction.NORTH, Direction.WEST]
}

def navigate(grid, x, y, from_dir):
    char = grid[y][x]
    if char == '#':
        return None
    next_x = x
    next_y = y
    next_fromdir = None
    match (char, from_dir):
        case ('F', Direction.SOUTH):
            # coming from the south, so can exit to the east
            next_x = x+1
            possible_tiles = TILE_EXITS[Direction.EAST]
            next_fromdir = Direction.WEST
        case ('F', Direction.EAST):
            next_y = y + 1
            possible_tiles = TILE_EXITS[Direction.SOUTH]
            next_fromdir = Direction.NORTH
        case('7', Direction.WEST):
            next_y = y + 1
            possible_tiles = TILE_EXITS[Direction.SOUTH]
            next_fromdir = Direction.NORTH
        case('7', Direction.SOUTH):
            next_x = x-1
            possible_tiles = TILE_EXITS[Direction.WEST]
            next_fromdir = Direction.EAST
        case('J', Direction.NORTH):
            next_x = x-1
            possible_tiles = TILE_EXITS[Direction.WEST]
            next_fromdir = Direction.EAST
        case('J', Direction.WEST):
            next_y = y - 1
            possible_tiles = TILE_EXITS[Direction.NORTH]
            next_fromdir = Direction.SOUTH
        case('L', Direction.NORTH):
            next_x = x+1
            possible_tiles = TILE_EXITS[Direction.EAST]
            next_fromdir = Direction.WEST
        case('L', Direction.EAST):
            next_y = y - 1
            possible_tiles = TILE_EXITS[Direction.NORTH]
            next_fromdir = Direction.SOUTH
        case('|', Direction.NORTH):
            next_y = y + 1
            possible_tiles = TILE_EXITS[Direction.SOUTH] 
            next_fromdir = Direction.NORTH
        case('|', Direction.SOUTH):
            next_y = y - 1
            possible_tiles = TILE_EXITS[Direction.NORTH]
            next_fromdir = Direction.SOUTH
        case('-', Direction.EAST):
            next_x = x - 1
            possible_tiles = TILE_EXITS[Direction.WEST]
            next_fromdir = Direction.EAST
        case('-', Direction.WEST):
            next_x = x+1
            possible_tiles = TILE_EXITS[Direction.EAST]
            next_fromdir = Direction.WEST
            
    return next_x, next_y, next_fromdir, possible_tiles

def follow_path(grid, x, y, seen, path_len, max_path, from_dir):
    seen_key = f"{x},{y}"
    if seen_key in seen:
        # looping
        return False

    if path_len == max_path:
        # done
        return True
    next_x, next_y, next_fromdir, possible_tiles = navigate(grid, x, y, from_dir)
           
    if len(possible_tiles) == 0:
        return False
    if next_x < 0 or next_y < 0 or next_x >= len(grid[0]) or next_y >= len(grid):
        return False
    old_tileval = grid[next_y][next_x]
    if old_tileval != '.':
        if old_tileval not in possible_tiles:
            return False
        else:
            seen.add(seen_key)
            if follow_path(grid, next_x, next_y, seen, path_len + 1, max_path, next_fromdir):
                return True
            seen.remove(seen_key)
            return False
            
    else:
        neighbours = get_neighbours(grid, next_x, next_y)
        valid_candidates = deduce_possible_values(neighbours, next_fromdir)
        seen.add(seen_key)
        for candidate in possible_tiles:
            if candidate in valid_candidates:
                grid[next_y][next_x] = candidate
                if follow_path(grid, next_x, next_y, seen, path_len + 1, max_path, next_fromdir):
                    # we're done
                    return True
        # none of those paths work, so put back the original value
        grid[next_y][next_x] = old_tileval
        seen.remove(seen_key)
        return False

def fully_populate_grid(grid):
    width = len(grid[0])
    height = len(grid)
    max_pathlen = width * height - num_els(grid, '#')
    # fan out from the top corner as if we came from the south
    seen = set()
    follow_path(grid, 0, 0, seen, 1, max_pathlen, Direction.SOUTH)

cell_vals = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
    '.': 0,
    '#': 0
}

def sum_grid(grid):
    total = 0
    y = 1
    for row in grid:
        x = y
        for cell in row:
            total += x * cell_vals[cell]
            x += 1000
        y += 1
    return total

def print_grid(grid):
    for row in grid:
        print(''.join(row))

def part1(filename):
    lines = read_lines_from_file(filename)
    grid = build_grid_from_lines(lines)
    simple_populate_grid(grid)
    #print_grid(grid)
    print(sum_grid(grid))

part1('../inputs/day9_example.txt')
part1('../inputs/day9.txt')

# --------------------------------------

def forms_short_loop(grid, x, y, from_dir):
    """
    Returns True if the path from (x,y) in direction from_dir forms a short loop.
    A short loop is defined as a path that returns to the starting point.
    Assume that the grid is valid so far so we will not see a loop otherwise (no need to track where we have been).
    Also, If we go out of bounds or hit a #, then we treat it like a short loop because the path is invalid.
    """
    start = (x, y)
    tiles_to_reset = []
    try:
        while True:
            if grid[y][x] == '#':
                # okay, not a short loop, but it is not a valid path either.
                return True

            result = navigate(grid, x, y, from_dir)
            if result is None:
                return True     # Invalid path, so treat it like a short loop.
            next_x, next_y, next_fromdir, possible_tiles = result
            if next_x < 0 or next_y < 0 or next_x >= len(grid[0]) or next_y >= len(grid):
                return True     # Out of bounds, so treat it like a short loop.

            next_pos = (next_x, next_y)
            if next_pos == start:
                return grid[start[1]][start[0]] in possible_tiles

            next_tile = grid[next_y][next_x]
            if next_tile == '#':
                return True
            if next_tile == '.':
                candidates = deduce_possible_values(
                    get_neighbours(grid, next_x, next_y), next_fromdir
                )
                candidates = [tile for tile in candidates if tile in possible_tiles]
                if len(candidates) != 1:
                    return False
                grid[next_y][next_x] = candidates[0]
                tiles_to_reset.append(next_pos)
            elif next_tile not in possible_tiles:
                return True     # Invalid path, so treat it like a short loop.

            x, y, from_dir = next_x, next_y, next_fromdir
    finally:
        for tile_x, tile_y in tiles_to_reset:
            grid[tile_y][tile_x] = '.'

def eliminate_short_loops(grid):
    any_change = False
    grid_changed = True
    width = len(grid[0])
    height = len(grid)
    while grid_changed:
        grid_changed = False
        for y in range(0, height):
            for x in range(0, width):
                if grid[y][x] == '.':
                    neighbours = get_neighbours(grid, x, y)
                    deduced_values = deduce_possible_values(neighbours)
                    if len(deduced_values) > 1:
                        # Eliminate candidates whose forced path forms a short loop.
                        for candidate in deduced_values.copy():
                            grid[y][x] = candidate
                            if forms_short_loop(grid, x, y, EXITS[candidate][0]):
                                # this candidate forms a short loop, so eliminate it.
                                deduced_values.remove(candidate)
                        if len(deduced_values) == 1:
                            grid[y][x] = deduced_values[0]
                            grid_changed = True
                            any_change = True
                        else:
                            grid[y][x] = '.'
    return any_change

def part2(filename, debug = True):
    lines = read_lines_from_file(filename)
    grid = build_grid_from_lines(lines)
    while True:
        any_change = simple_populate_grid(grid)
        any_change |= eliminate_short_loops(grid)
        if not any_change:
            break

    # Hopefully there are not many '.' cells left now so the DFS will be quick.
    fully_populate_grid(grid)
    if debug:
        print_grid(grid)
    print(sum_grid(grid))

import sys
sys.setrecursionlimit(141 * 141)

part2('../inputs/day9_example.txt')
part2('../inputs/day9.txt', False)