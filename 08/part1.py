import sys
lines = [line for line in sys.stdin.read().split('\n')]

def dist(a, b):
    return (a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2

boxes = [tuple(map(int, line.split(","))) for line in lines]
n = len(boxes)

edges = sorted([(i, j) for i in range(n) for j in range(i + 1, n)], key=lambda tup: dist(boxes[tup[0]], boxes[tup[1]]))[:1000]
# print(edges)

adj = [[] for _ in range(n)]
for a, b in edges:
    adj[a].append(b)
    adj[b].append(a)

components = []

vis = [False for _ in range(n)]

for i in range(n):
    if vis[i]:
        continue
    q = [i]
    vis[i] = True
    for node in q:
        for neighbor in adj[node]:
            if not vis[neighbor]:
                vis[neighbor] = True
                q.append(neighbor)
    components.append(q)

components.sort(key=len, reverse=True)
# print(components)

print(len(components[0]) * len(components[1]) * len(components[2]))