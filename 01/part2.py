import sys
itr = (line for line in sys.stdin.read().split('\n'))
INP = lambda: next(itr)

cur = 50
tot = 0

for instruction in itr:
    amount = int(instruction[1:])
    if instruction[0] == "L":
        dir = -1
    else:
        dir = 1
    for _ in range(amount):
        cur += dir
        if cur % 100 == 0:
            tot += 1

print(tot)