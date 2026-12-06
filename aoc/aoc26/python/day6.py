import os

def read_lines_from_file(filepath):
    with open(os.path.join(os.path.dirname(__file__), filepath), 'r') as f:
        return [line.strip() for line in f.readlines()]

class Node:
    def __init__(self, id):
        self.nodes = dict()
        self.id = id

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

    def find_child_edges(self):
        return [node for node in iter(self.nodes.values()) if node.is_edge()]

    def find_child_edges_or_corners(self, exclusions):
        full_list =  [node for node in iter(self.nodes.values()) if node.is_edge() or node.is_corner()]
        return [n for n in full_list if n not in exclusions]


    def __repr__(self):
        return f"<Node {self.id}, num_children={len(self.nodes)}>"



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


graph = construct_graph(read_lines_from_file('../inputs/day6_example.txt'))
remove_edges(graph)

graph = construct_graph(read_lines_from_file('../inputs/day6.txt'))
remove_edges(graph)
