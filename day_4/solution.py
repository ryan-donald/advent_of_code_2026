with open("input.txt") as f:
    data = f.readlines()

# barcode: r o y g b v ?
# for '?', we can fill in any value

sum = 0

for line in data:
    # remove '\n'
    line = line.strip()

    # candidate length: 1, 2, 3, ... , len(line)
    for k in range(1, len(line)+1):
        # print(k) 

        # loop thorugh line for matching characters in candidate pattern
        failed = False
        for i in range(0, k):
            # substring starting at i with step size k
            check = line[i::k]

            # remove all '?'
            check = check.replace('?', '')

            # if check is all '?' it is fine
            if len(check) == 0:
                continue
            
            # if check is not all same character, k size is bad
            if check.count(check[0]) != len(check):
                failed=True
                break
        
        # if we looped through all characters for size k and it passes
        if not failed:
            # print(k)
            sum+=k
            break

print(sum)