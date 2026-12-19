from collections import deque

with open("input.txt") as f:
    data = f.read().strip()

arenas = data.split('\n\n')

for i in range(len(arenas)):
    arenas[i] = arenas[i].split('\n')


def bfs(arena, x, y):
    max_x = len(arena)
    max_y = len(arena[0])
    queue = deque([(x, y, 0)])
    visited = {(x, y)}

    while queue:
        x, y, steps = queue.popleft()

        if arena[x][y] == "S":
            return steps

        for dx, dy in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
            nx, ny = x + dx, y + dy
            if (
                0 <= nx < max_x
                and 0 <= ny < max_y
                and arena[nx][ny] != "#"
                and (nx, ny) not in visited
            ):
                visited.add((nx, ny))
                queue.append((nx, ny, steps + 1))

prod = 1
for arena in arenas:
    sum = 0
    for i in range(len(arena)):
        for j in range(len(arena[0])):
            if arena[i][j] == '@':
                sum += bfs(arena, i, j)
    
    prod *= sum

print(prod)