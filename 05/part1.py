import sys
lines = [line for line in sys.stdin.read().split('\n')]
itr = iter(lines)
INP = lambda: next(itr)


ranges = []


while (r := INP()) != "":
    a, b = map(int, r.split("-"))
    ranges.append((a, b))


n = len(lines) - len(ranges) - 1

nums = [int(INP()) for _ in range(n)]

tot = 0
for num in nums:
    for a, b in ranges:
        if a <= num <= b:
            tot += 1
            break


print(tot)