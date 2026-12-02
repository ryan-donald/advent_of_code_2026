def find_distance(data, key):
    curr = 0
    sum = 0
    next_val = 0

    for char in data:

        # get next index in roygbv
        next_val = key[char]

        # if same, full rotation
        if next_val == curr:
            sum += 6
        # if no wrap, just add difference, e.g. 3->5 add 5-3 = 2.
        elif curr < next_val:
            sum += (next_val - curr)
        # if wrap. 5->3, subtract difference from 6 (full rotation).  6-(5-3) = 4
        elif curr > next_val:
            sum += (6 - (curr - next_val))

        curr = next_val

    return sum

data = None
with open("input.txt") as f:
    data = f.readline().strip()

key = {
    "r":0,
    "o":1,
    "y":2,
    "g":3,
    "b":4,
    "v":5
}

print(find_distance(data, key))

optimal_order = {
    "r":6,
    "o":1,
    "y":2,
    "g":3,
    "b":4,
    "v":5
}

data = sorted(data, key= optimal_order.get, reverse=True)
print(find_distance(data, key))