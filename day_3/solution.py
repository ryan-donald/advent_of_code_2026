def check_square(grid, start, edge_size):
    row, col = start
    if row + edge_size >= len(grid) or \
       col + edge_size >= len(grid[0]):
        return False

    if grid[row + edge_size][col] == "#" and \
       grid[row + edge_size][col + edge_size] == "#" and \
       grid[row][col + edge_size] == "#":
        return True

    return False


def check_candidate(grid, start):
    row, col = start
    count = 0
    for i in range(col + 1, len(grid[0])):
        if grid[row][i] == "#":
            if check_square(grid, start, i - col):
                count += 1

    return count


with open("input.txt") as f:
    data = f.read().splitlines()

total_count = 0
for row, line in enumerate(data):
    for col, char in enumerate(line):
        if char != "#":
            continue

        total_count += check_candidate(data, (row, col))

print(total_count)
