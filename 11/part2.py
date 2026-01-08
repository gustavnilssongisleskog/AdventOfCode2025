import sys
lines = [line.replace(":", "") for line in sys.stdin.read().split('\n')]


name_to_id = {}
for line in lines:
    for word in line.split():
        if word not in name_to_id:
            name_to_id[word] = len(name_to_id)


n = len(name_to_id)
adj = [[] for _ in range(n)]
for line in lines:
    words = line.split()
    a = name_to_id[words[0]]
    adj[a] = [name_to_id[word] for word in words[1:]]

svr = name_to_id["svr"] 
fft = name_to_id["fft"] 
dac = name_to_id["dac"]

big_adj = [[] for _ in range(4 * n)]
for node in range(n):
    for neighbor in adj[node]:
        for code in range(4):
            if node == fft:
                rec = code | 2
            elif node == dac:
                rec = code | 1
            else:
                rec = code
            big_adj[node + code * n].append(neighbor + rec * n)





count = [0] * (4 * n)
for i in range(4 * n):
    for neighbor in big_adj[i]:
        count[neighbor] += 1


# code * n + node = id
# id % n = node


ways = [0] * (4 * n)

ways[svr] = 1

q = []
for i in range(4 * n):
    if count[i] == 0:
        q.append(i)

for node in q:
    for neighbor in big_adj[node]:
        ways[neighbor] += ways[node]
        count[neighbor] -= 1
        if count[neighbor] == 0:
            q.append(neighbor)

print(ways[name_to_id["out"] + 3 * n])