import sys
from math import prod
lines = [line for line in sys.stdin.read().split('\n')]
itr = iter(lines)
INP = lambda: next(itr)

grid = lines[:-1]
n = len(grid)
for i in range(n):
    grid[i] = grid[i] + " "
m = len(grid[0])

ops = lines[-1].split()

answers = [1 if op == "*" else 0 for op in ops]

qid = 0
q_start = 0
for col in range(m):
    if not all(grid[row][col] == " " for row in range(n)):
        continue

    nums = []
    for c in range(q_start, col):
        strnum = "".join(grid[row][c] for row in range(n))
        num = int(strnum.replace(" ", ""))
        nums.append(num)
    
    if ops[qid] == "*":
        answers[qid] = prod(nums)
    else:
        answers[qid] = sum(nums)
    qid += 1
    q_start = col + 1


print(answers)

print(sum(answers))

