from collections import deque

with open("input.txt") as f:
    data = f.readlines()

class Node():
    
    def __init__(self, id):
        self.id = id
        self.connections = []

    def add(self, node):
        self.connections.append(node)

# gets node by id and creates new node if not created yet
def get_or_create_node(nodes, id):
    if id not in nodes:
        nodes[id] = Node(id)
    return nodes[id]

nodes = {}

# parse input and create graph
for line in data:
    left, right = line.strip().split('-')

    curr_node = get_or_create_node(nodes, left)
    
    for connection in right.split(','):
        next_node = get_or_create_node(nodes, connection)
        curr_node.add(next_node)
        next_node.add(curr_node)

# input represents a square grid.
# we need to init queue with all nodes in outer layer, then do BFS

outer_layer = [node for node in nodes.values() if len(node.connections) < 4]
visited = set(outer_layer)
queue = deque(outer_layer)

curr_node = None
while queue:
    curr_node = queue.popleft()
    for neighbor in curr_node.connections:
        if neighbor not in visited:
            visited.add(neighbor)
            queue.append(neighbor)

print(curr_node.id)