with open("input.txt") as f:
    data = f.readlines()

acc = 2026

for line in data:
    line = line.strip().split(" ")
    line = line[2:]

    #print(line)
    
    other_value = 0
    operand = None

    condition_pass = False
    # check if statement
    if 'if' in line:
        condition_val = int(line[-1])
        #print(condition_val)

        # check condition and store value
        if line[-2] == '>':
            if acc > condition_val:
                condition_pass = True
        else:
            if acc < condition_val:
                condition_pass = True
        #print(acc)
        #print(condition_pass)
        if condition_pass == False:
            continue


    # first component of statement is either integer or acc
    if (line[0] != "acc"):
        other_value = int(line[0])

        # if first component is int, it will be acc = int - acc or int + acc
        if line[1] == '+':
            acc = other_value + acc
        else:
            acc = other_value - acc

    # first component is acc
    else:
        other_value = int(line[2])

        # if first is acc, it will be acc + int or acc - int
        if line[1] == '+':
            acc += other_value
        else:
            acc -= other_value

print(acc)