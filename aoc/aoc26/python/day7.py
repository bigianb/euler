import os

def read_lines_from_file(filepath):
    with open(os.path.join(os.path.dirname(__file__), filepath), 'r') as f:
        return [line.strip() for line in f.readlines()]

class Location:
    def __init__(self, id, operator, x, y, loc1 = None, loc2 = None):
        self.id = id
        self.operator = operator
        self.x = x
        self.y = y
        self.loc1 = loc1
        self.loc2 = loc2
        self.resolved_x = None
        self.resolved_y = None


def resolve(loc, locations):
    if loc.resolved_x is not None:
        return loc.resolved_x, loc.resolved_y
    if loc.operator == 'at':
        loc.resolved_x = loc.x
        loc.resolved_y = loc.y
    elif loc.operator == 'from':
        x1, y1 = resolve(locations[loc.loc1], locations)
        loc.resolved_x = x1+loc.x
        loc.resolved_y = y1+loc.y
    elif loc.operator == 'between':
        x1, y1 = resolve(locations[loc.loc1], locations)
        x2, y2 = resolve(locations[loc.loc2], locations)
        loc.resolved_x = (x1+x2)/2
        loc.resolved_y = (y1+y2)/2
    else:
        raise(f'unknown operator {loc.operator}')
    return loc.resolved_x, loc.resolved_y
    

def parse_locations(lines):
    locs = dict()
    for line in lines:
        id, _is, arg, rest = line.split(' ', 3)
        if arg == "at":
            x, y = rest.split(",")
            locs[id] = Location(id, arg, int(x), int(y))
        elif arg == "between":
            l1,l2 = rest.split(" and ")
            locs[id] = Location(id, arg, 0,0,l1,l2)
        else:
            x,y = arg.split(",")
            _from, l1 = rest.split(" ")
            locs[id] = Location(id, "from", int(x), int(y), l1)

    additions = []
    for loc in iter(locs.values()):
        if loc.operator == 'from' and loc.loc1 not in locs:
            additions.append(Location(loc.loc1, "from", -loc.x, -loc.y, loc.id))
    for a in additions:
        locs[a.id] = a
    return locs


locations = parse_locations(read_lines_from_file('../inputs/day7_example.txt'))
print(resolve(locations['SHOVEL'], locations))

locations = parse_locations(read_lines_from_file('../inputs/day7.txt'))
print("Shovel is at")
print(resolve(locations['SHOVEL'], locations))
