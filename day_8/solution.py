import math

with open("input.txt") as f:
    data = f.readlines()

seed = data[0].split(" ")[1].strip()
start = int(data[1].split(" ")[2]) + 100000000000000
length = int(data[2].split(" ")[2])

# number of iterations needed:

target = start - len(seed)
k = (math.isqrt(8 * (target - 1) + 1) + 1) // 2
n = k * (k + 1) // 2

print(n)

result = ""
for i in range(length):
    pos = start + i

    while pos > len(seed):
        target = pos - len(seed)
        
        # either the correct iteration or one less
        k = math.isqrt(2 * target)

        # if one less (number of chars added is less than target)
        if k * (k+1) // 2 < target: 
            k += 1

        n = k * (k + 1) // 2
        pos = k + (n-target)

    result += seed[pos - 1]
    print(pos, n)

print(result)