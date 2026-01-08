import sys
lines = [line for line in sys.stdin.read().split('\n')]
itr = iter(lines)
INP = lambda: next(itr)

n = len(lines)

points = [tuple(map(int, line.split(","))) for line in lines]

maxi = 0
for i in range(n):
    for j in range(i + 1, n):
        maxi = max(maxi, (abs(points[i][0] - points[j][0]) + 1) * (abs(points[i][1] - points[j][1]) + 1))


print(maxi)