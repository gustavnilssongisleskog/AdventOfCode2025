import sys
grid = [line for line in sys.stdin.read().split('\n')]

n = len(grid)
m = len(grid[0])

num_ways = [[0] * m for _ in range(n)]

for i in range(m):
    if grid[0][i] == "S":
        num_ways[0][i] = 1


for row in range(n - 1):
    for col in range(m):
        if grid[row][col] == ".":
            num_ways[row + 1][col] += num_ways[row][col]
            continue
        num_ways[row + 1][col + 1] += num_ways[row][col]
        num_ways[row + 1][col - 1] += num_ways[row][col]


print(sum(num_ways[-1]))