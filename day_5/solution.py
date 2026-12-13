from collections import deque

data = None
with open("input.txt") as f:
    data = f.readline().strip()

#DFS probably. depth3
# need to cache it most likely

# button [A] = append A
# [*A] = multiplies curr value by A
# [/A] = divide value by A
# [A->B] replace all A with B
# [oct] replace display with octal
# [bksp] remove rightmost digit.

buttons = data.replace('[', '').replace(']','').split(' ')

print(buttons)

def button_parse(state, buttons, idx):

    # octal
    if buttons[idx] == 'oct':
        return int(oct(state)[2:])
    # remove rightmost value
    elif(buttons[idx] == 'bksp'):
        return state // 10
    # multiply by A
    elif (buttons[idx][0] == '*'):
        return state * int(buttons[idx][1])
    # divide by A
    elif(buttons[idx][0] == '/'):
        return state // int(buttons[idx][1])
    # replace A with B
    elif('->' in buttons[idx]):
        a = buttons[idx][0]
        b = buttons[idx][3]
        string = str(state).replace(a, b)
        return int(string)
    # append A
    else:
        return state*10+int(buttons[idx][0])

state = 0

seen = {0}
current = {0}
# depth
# for i in range(3):  #PART 1
while current:  # PART 2
    next_level = set()

    for state in current:
        for button in range(len(buttons)):
            res = button_parse(state, buttons, button)
            if res < 10000: # PART 2
                next_level.add(button_parse(state, buttons, button))

    current = next_level-seen

    seen.update(current)

print(sum(seen))