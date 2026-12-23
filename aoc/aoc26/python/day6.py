import os

def read_lines_from_file(filepath):
    with open(os.path.join(os.path.dirname(__file__), filepath), 'r') as f:
        return [line.strip() for line in f.readlines()]

class Node:
    def __init__(self, id):
        self.nodes = dict()
        self.id = id
        self.coord = None

    def add(self, x):
        if x.id not in self.nodes:
            self.nodes[x.id] = x

    def remove(self,x):
        if x.id in self.nodes:
            del(self.nodes[x.id])

    def destruct(self):
        for node in self.nodes.values():
            node.remove(self)
        self.nodes.clear()

    def is_corner(self):
        return len(self.nodes) == 2

    def is_edge(self):
        return len(self.nodes) == 3

    def find_child_edges(self, exclusions=[]):
        return [node for node in iter(self.nodes.values()) if node.is_edge() and node not in exclusions]

    def find_child_edges_or_corners(self, exclusions):
        full_list =  [node for node in iter(self.nodes.values()) if node.is_edge() or node.is_corner()]
        return [n for n in full_list if n not in exclusions]

    def unseen_neighbors(self, seen):
        return [node for node in iter(self.nodes.values()) if node not in seen]

    def __repr__(self):
        return f"<Node {self.id}, num_children={len(self.nodes)}, coord={self.coord}>"



def construct_graph(edges):
    nodes = dict()
    for edge in edges:
        from_to = edge.split('-')
        from_id = from_to[0]
        if from_id not in nodes:
            nodes[from_id] = Node(from_id)
        from_node = nodes[from_id]
        for to_id in from_to[1].split(','):
            if to_id not in nodes:
                nodes[to_id] = Node(to_id)
            to_node = nodes[to_id]
            to_node.add(from_node)
            from_node.add(to_node)

    return nodes

def remove_edges(graph):
    
    while len(graph) > 1:
        corners = [node for node in iter(graph.values()) if node.is_corner()]
        #print(f"Corners = {corners}\n")
        corner = corners[0]

        # we can't delete as we're traversing because it will mess up the logic
        nodes_to_delete = []
    
        #print(f"starting from node {corner.id}")
        edge = corner.find_child_edges()[0]
        #print(f"proceeding via edge {edge.id}")
        # loop around the perimiter.
        while len(edge.find_child_edges_or_corners(nodes_to_delete)) > 0:
            next = edge.find_child_edges_or_corners(nodes_to_delete)[0]
            nodes_to_delete.append(edge)
            edge = next
        nodes_to_delete.append(edge)
        for n in nodes_to_delete:
            n.destruct()
            del(graph[n.id])

    print(graph)

def assign_coords(graph):
    seen = set()
    corners = [node for node in iter(graph.values()) if node.is_corner()]
    corner = corners[0]
    right = corner.find_child_edges()[0]

    top_row = [corner]
    while right:
        top_row.append(right)
        unseen = right.find_child_edges_or_corners(top_row)
        next_corner = next((node for node in unseen if node.is_corner()), None)
        if next_corner:
            top_row.append(next_corner)
            break
        right = unseen[0] if unseen else None

    y=0
    while True:
        x=0
        for node in top_row:
            node.coord = (x, y)
            seen.add(node)
            x += 1
        y += 1
        downs = top_row[0].unseen_neighbors(seen)
        if len(downs) == 0:
            break
        next_row = []
        for node in top_row:
            down = node.unseen_neighbors(seen)[0]
            next_row.append(down)
        top_row = next_row
    return y


graph = construct_graph(read_lines_from_file('../inputs/day6_example.txt'))
remove_edges(graph)

graph = construct_graph(read_lines_from_file('../inputs/day6.txt'))
remove_edges(graph)


def delta(s, t):
    return (t[0] - s[0], t[1] - s[1])

def consistent_deltas(s1, t1, s2, t2, s3, t3):
    d1 = delta(s1, t1)
    d2 = delta(s2, t2)
    d3 = delta(s3, t3)

    print(f"deltas {d1}, {d2}, {d3}")

    return d1 == d2 and d2 == d3

def rotate1(height, s):
    return (height - 1 - s[1], s[0])

def rotate(height, s1, s2, s3, s7):
    t1 = rotate1(height, s1)
    t2 = rotate1(height, s2)
    t3 = rotate1(height, s3)
    t7 = rotate1(height, s7)
                
    return t1, t2, t3, t7


def part2(filepath, id, target1, target2, target3):
    graph = construct_graph(read_lines_from_file(filepath))
    height = assign_coords(graph)

    source1 = graph['1'].coord
    source2 = graph['2'].coord
    source3 = graph['3'].coord
    source7 = graph[id].coord

    for i in range (0, 4):
        source1, source2, source3, source7 = rotate(height, source1, source2, source3, source7)
        if consistent_deltas(source1, target1, source2, target2, source3, target3):
            d = delta(source1, target1)
            return (source7[0] + d[0], source7[1] + d[1])

    # try a flip
    source1 = (source1[0], height - source1[1])
    source2 = (source2[0], height - source2[1])
    source3 = (source3[0], height - source3[1])
    source7 = (source7[0], height - source7[1])
    for i in range (0, 4):
        source1, source2, source3, source7 = rotate(height, source1, source2, source3, source7)
        if consistent_deltas(source1, target1, source2, target2, source3, target3):
            d = delta(source1, target1)
            return (source7[0] + d[0], source7[1] + d[1])

print (part2('../inputs/day6_example.txt', '7', (11, 20), (10, 22), (12, 20)))
print (part2('../inputs/day6.txt', '2026', (47, 30), (29, 59), (56, 35)))
