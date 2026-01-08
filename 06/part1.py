import sys
lines = [line for line in sys.stdin.read().split('\n')]
itr = iter(lines)
INP = lambda: next(itr)

grid = []
n = len(lines)
for _ in range(n - 1):
    grid.append(list(map(int, INP().split())))

ops = INP().split()
m = len(ops)

answers = [1 if op == "*" else 0 for op in ops]
for i in range(n - 1):
    for j in range(m):
        if ops[j] == "*":
            answers[j] *= grid[i][j]
        else:
            answers[j] += grid[i][j]


print(sum(answers))