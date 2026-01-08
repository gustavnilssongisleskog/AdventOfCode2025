ranges = [tuple(map(int, r.split("-"))) for r in input().split(",")]

maxid = max(r[1] for r in ranges)
top = len(str(maxid)) // 2

tot = 0

invalids = set()

for i in range(10**top):
    string = str(i)
    for _ in range(15):
        string = string + str(i)
        check = int(string)
        invalid = any(r[0] <= check <= r[1] for r in ranges)
        if invalid:
            invalids.add(check)


print(sum(invalids))