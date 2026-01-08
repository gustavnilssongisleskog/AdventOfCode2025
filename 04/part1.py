import sys
grid = [line for line in sys.stdin.read().split('\n')]

tot = 0

n = len(grid)
m = len(grid[0])

for i in range(n):
    for j in range(m):
        count = 0
        if grid[i][j] != "@":
            continue
        for ii in range(max(0, i - 1), min(n, i + 2)):
            for jj in range(max(0, j - 1), min(m, j + 2)):
                if grid[ii][jj] == "@":
                    count += 1
        if count <= 4:
            tot += 1

print(tot)