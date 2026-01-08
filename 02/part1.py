ranges = [tuple(map(int, r.split("-"))) for r in input().split(",")]

maxid = max(r[1] for r in ranges)
top = len(str(maxid)) // 2

tot = 0

for i in range(10**top):
    check = int(str(i) + str(i))
    invalid = any(r[0] <= check <= r[1] for r in ranges)
    if invalid:
        tot += check


print(tot)