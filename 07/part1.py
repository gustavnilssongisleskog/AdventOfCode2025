import sys
grid = [line for line in sys.stdin.read().split('\n')]

n = len(grid)
m = len(grid[0])

q = []
tot = 0
vis = set()

for i in range(m):
    if grid[0][i] == "S":
        q.append((0, i))
        vis.add((0, i))

for row, col in q:
    if row == n - 1:
        continue
    if grid[row][col] == ".":
        if (row + 1, col) not in vis:
            q.append((row + 1, col))
            vis.add((row + 1, col))
        continue
    
    tot += 1
    if (row, col - 1) not in vis:
        q.append((row, col - 1))
        vis.add((row, col - 1))
    if (row, col + 1) not in vis:
        q.append((row, col + 1))
        vis.add((row, col + 1))


print(tot)