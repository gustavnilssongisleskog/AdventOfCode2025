import sys
grid = [line for line in sys.stdin.read().split('\n')]

n = len(grid)
m = len(grid[0])

left = [[0] * m for _ in range(n)]

for i in range(n):
    for j in range(m):
        count = 0
        if grid[i][j] != "@":
            left[i][j] = 100
            continue
        for ii in range(max(0, i - 1), min(n, i + 2)):
            for jj in range(max(0, j - 1), min(m, j + 2)):
                if grid[ii][jj] == "@":
                    count += 1
        left[i][j] = count - 1

q = []
for i in range(n):
    for j in range(m):
        if left[i][j] < 4:
            q.append((i, j))

for i, j in q:
    for ii in range(max(0, i - 1), min(n, i + 2)):
        for jj in range(max(0, j - 1), min(m, j + 2)):
            left[ii][jj] -= 1
            if left[ii][jj] == 3:
                q.append((ii, jj))


print(len(q))