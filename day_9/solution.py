with open("input.txt") as f:
    data = [list(line.strip()) for line in f]

# for checking up down left right
traces_entering = [
    {'|', 'F', '7'},
    {'|', 'L', 'J'},
    {'-','F','L'},
    {'-','7','J'}
]

# lookup for the correct trace to place in cell
trace_lookup = {
    "UD": "|",
    "LR": "-",
    "DR": "F",
    "DL": "7",
    "UR": "L",
    "UL": "J",
}

#valid traces
traces = ['-', '|', 'F', '7', 'L', 'J']

max_y = len(data)
max_x = len(data[0])

# finds if an unknown trace can be determined here.
def find_valid_trace(data, x, y):
    yes = ""
    no = ""
    #up
    if y == 0:
        no += "U"
    elif data[y - 1][x] in traces_entering[0]:
        yes += "U"
    elif data[y - 1][x] != '.':
        no += "U"
    #down
    if y == max_y - 1:
        no += "D"
    elif data[y + 1][x] in traces_entering[1]:
        yes += "D"
    elif data[y + 1][x] != '.':
        no += "D"
    #left
    if x == 0:
        no += "L"
    elif data[y][x - 1] in traces_entering[2]:
        yes += "L"
    elif data[y][x - 1] != '.':
        no += "L"
    #right
    if x == max_x - 1:
        no += "R"
    elif data[y][x + 1] in traces_entering[3]:
        yes += "R"
    elif data[y][x + 1] != '.':
        no += "R"

    if len(yes) == 2:
        return trace_lookup[yes]
    elif len(no) == 2:
        key = "UDLR".replace(no[0], '').replace(no[1], '')
        return trace_lookup[key]
    
    return '.'

pre_trace_count = -1
after_trace_count = 0

while (pre_trace_count != after_trace_count):
    pre_trace_count = after_trace_count
    after_trace_count = 0

    for y in range(max_y):
        for x in range(max_x):
            char = data[y][x]
            
            if (char == '#'):
                continue
            elif (char in traces):
                after_trace_count+=1
            else:
                new_char = find_valid_trace(data, x, y)
                if new_char != '.':
                    data[y][x] = new_char
                    after_trace_count+=1
    

print_costs = {
    '|':2,
    '-':3,
    'F':5,
    '7':7,
    'L':11,
    'J':13
}

cost = 0

for y in range(max_y):
    for x in range(max_x):

        if data[y][x] in traces:
            cost += ((1 + x*1000 + y) * print_costs[data[y][x]])

print(cost)
