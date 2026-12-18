with open("input.txt") as f:
    data = f.readlines()

nodes = {}

class Node():
    
    def __init__(self, id, x, y):
        self.id = id
        self.x = x
        self.y = y

i = 0

while len(data) > 0:
    if i >= len(data):
        i = 0
    line = data[i]

    substrings = line.strip().split(" ")

    if "is at" in line:
        curr_id = substrings[0]
        pos = substrings[3].split(',')
        x = int(pos[0])
        y = int(pos[1])

        curr_node = Node(curr_id, x, y)
        nodes[curr_id] = curr_node
        data.pop(i)
    
    else:

        if "SHOVEL" in line:
            if substrings[3] in nodes and substrings[5] in nodes:
                x = (nodes[substrings[3]].x + nodes[substrings[5]].x) // 2
                y = (nodes[substrings[3]].y + nodes[substrings[5]].y) // 2

                print(x,y)
                break

        elif "between" in line:
            # if A and B are in nodes, create node and remove
            if substrings[3] in nodes and substrings[5] in nodes:
                curr_id = substrings[0]
                x = (nodes[substrings[3]].x + nodes[substrings[5]].x) // 2
                y = (nodes[substrings[3]].y + nodes[substrings[5]].y) // 2

                curr_node = Node(curr_id, x, y)
                nodes[curr_id] = curr_node
                data.pop(i)
        else:
            if substrings[4] in nodes:
                curr_id = substrings[0]
                pos = substrings[2].split(',')
                x = int(nodes[substrings[4]].x + int(pos[0]))
                y = int(nodes[substrings[4]].y + int(pos[1]))
                curr_node = Node(curr_id, x, y)
                nodes[curr_id] = curr_node

                data.pop(i)
                
    i += 1