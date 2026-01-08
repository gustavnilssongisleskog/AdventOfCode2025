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



count = [0] * n
for i in range(n):
    for neighbor in adj[i]:
        count[neighbor] += 1


ways = [0] * n
ways[name_to_id["you"]] = 1

q = []
for i in range(n):
    if count[i] == 0:
        q.append(i)

for node in q:
    for neighbor in adj[node]:
        ways[neighbor] += ways[node]
        count[neighbor] -= 1
        if count[neighbor] == 0:
            q.append(neighbor)

print(ways[name_to_id["out"]])