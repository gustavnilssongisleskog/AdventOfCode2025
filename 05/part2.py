import sys
lines = [line for line in sys.stdin.read().split('\n')]
itr = iter(lines)
INP = lambda: next(itr)


ranges = []


while (r := INP()) != "":
    a, b = map(int, r.split("-"))
    ranges.append((a, b))


ranges.sort()

tot = 0

lo = ranges[0][0]
hi = ranges[0][1]

for a, b in ranges:
    if a <= hi + 1:
        hi = max(hi, b)
        continue

    tot += hi - lo + 1
    lo = a
    hi = b


tot += hi - lo + 1

print(tot)