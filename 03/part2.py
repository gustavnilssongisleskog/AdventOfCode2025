import sys
lines = [line for line in sys.stdin.read().split('\n')]
itr = iter(lines)
INP = lambda: next(itr)




def jolt(bank):
    m = len(bank)
    tot_left = 12
    dp = [[0] * (tot_left + 1) for _ in range(m + 1)]
    for pos in range(m - 1, -1, -1):
        for left in range(1, tot_left + 1):
            if left > m - pos:
                continue
            dp[pos][left] = max(dp[pos + 1][left], 10 ** (left - 1) * int(bank[pos]) + dp[pos + 1][left - 1])
    
    return dp[0][tot_left]

n = len(lines)
tot = 0

for _ in range(n):
    bank = INP()
    tot += jolt(bank)


print(tot)