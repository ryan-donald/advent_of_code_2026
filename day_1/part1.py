from collections import defaultdict
data = []
with open("input.txt") as f:
    data = f.readlines()

ids = defaultdict(int)

for line in data:
    ids[int(line)] += 1

descending = sorted(ids.items(), key=lambda item: item[1], reverse=True)
ascending = sorted(ids.items(), key=lambda item: item[1])

print(descending[0][0] * descending[1][0] * descending[2][0])
print(ascending[0][0] * ascending[1][0] * ascending[2][0])

