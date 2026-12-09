with open("input.txt") as f:
    data = f.readlines()

seed = data[0].split(" ")[1].strip()
start = int(data[1].split(" ")[2])# + 100000000000000
length = int(data[2].split(" ")[2])

next_append = None
n = 1
while len(seed) < length+start:
    # start at n letter, n-1 idx, then go n letters.
    next_append = seed[n-1:n-1+n]

    seed += "".join(reversed(next_append))

    n+=1
    
print(seed[start-1:start-1+length])

    