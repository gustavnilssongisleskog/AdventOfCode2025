import sys
lines = [line for line in sys.stdin.read().split('\n')]
itr = iter(lines)
INP = lambda: next(itr)


n = len(lines)
tot = 0

for _ in range(n):
    bank = INP()
    m = len(bank)
    maxi = 0
    for i in range(m):
        for j in range(i + 1, m):
            maxi = max(maxi, int(bank[i] + bank[j]))
    tot += maxi


print(tot)