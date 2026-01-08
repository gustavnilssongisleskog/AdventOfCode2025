import sys
lines = [line for line in sys.stdin.read().split('\n')]

n = len(lines)

points = [tuple(map(int, line.split(","))) for line in lines]

# maxi = 0
# for i in range(n):
#     for j in range(i + 1, n):
#         maxi = max(maxi, (abs(points[i][0] - points[j][0]) + 1) * (abs(points[i][1] - points[j][1]) + 1))

def point_dist(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1])

def add(a, b):
    return (a[0] + b[0], a[1] + b[1])

def sub(a, b):
    return (a[0] - b[0], a[1] - b[1])

def is_ccw(a, b, c):
    u = sub(a, b)
    v = sub(c, b)
    return det(v, u) >= 0

def det(a, b):
    return a[0] * b[1] - a[1] * b[0]

def dot(a, b):
    return a[0] * b[0] + a[1] * b[1]

def get_dir(fro, to):
    dir = sub(to, fro)
    d = point_dist(fro, to)
    dir = (dir[0] // d, dir[1] // d)
    return dir

def normal(a, b):
    dir = get_dir(a, b)
    n = (-dir[1], dir[0])
    return n

def left_of_line(fro, to, point):
    n = normal(fro, to)
    shift = sub(point, fro)
    dist = dot(n, shift)
    return dist >= 0

def cross(a, b):
    return (
        det(a[1:], b[1:]),
        -det(a[::2], b[::2]),
        det(a[:2], b[:2])
    )

def line_intersect(l1, l2):
    point = cross(l1, l2)
    if point[2] == 0:
        return None
    assert point[0] % point[2] == 0 and point[1] % point[2] == 0
    inter = (point[0] // point[2], point[1] // point[2])
    return inter

def point_line_intersect(a, b, c, d):
    l1 = cross(a + (1,), b + (1,))
    l2 = cross(c + (1,), d + (1,))
    inter = line_intersect(l1, l2)
    if inter is None:
        return None
    if point_dist(a, inter) + point_dist(inter, b) > point_dist(a, b):
        return None
    if point_dist(c, inter) + point_dist(inter, d) > point_dist(c, d):
        return None
    # if inter == c or inter == d:
    #     return None
    return inter

def inside_rectangle(a, b, c, d, point):
    max_x = max(a[0], b[0], c[0], d[0])
    min_x = min(a[0], b[0], c[0], d[0])
    max_y = max(a[1], b[1], c[1], d[1])
    min_y = min(a[1], b[1], c[1], d[1])
    return min_x <= point[0] <= max_x and min_y <= point[1] <= max_y

# print(point_line_intersect(
#     (0, 0),
#     (0, 3),
#     (0, 1),
#     (0, -1)
# ))

# exit()

dist = 0
for i in range(1, n):
    dist += point_dist(points[i - 1], points[i])

reds = set(points)
greens = set()
for i in range(n):
    dir = sub(points[i], points[i - 1])
    d = point_dist(points[i], points[i - 1])
    dir = (dir[0] // d, dir[1] // d)
    ortho = (dir[1], dir[0])
    cur = points[i - 1]
    for _ in range(d - 1):
        cur = add(cur, dir)
        greens.add(cur)
        assert add(cur, ortho) not in greens
        assert sub(cur, ortho) not in greens


print(len(greens))


def shoelace(points):
    n = len(points)
    s = 0
    for i in range(n):
        s += points[i - 1][0] * points[i][1] - points[i][0] * points[i - 1][1]
    s /= 2
    return s

print(dist)
print(shoelace(points))

maxi = 0

for i in range(n - 1):
    prev = points[i - 1]
    cur = points[i]
    next = points[i + 1]
    ccw = is_ccw(prev, cur, next)
    # print()
    # print(cur, ccw)
    for j in range(i, n):
        # Check if CCW
        corner = points[j]
        left1 = left_of_line(prev, cur, corner)
        left2 = left_of_line(cur, next, corner)
        # print("Testing corner:", corner)
        # print("Left of 1:", left1)
        # print("Left of 2:", left2)
        if ccw:
            if not (left1 and left2):
                continue
        else:
            if not (left1 or left2):
                continue
        
        side1 = (cur[0], corner[1])
        side2 = (corner[0], cur[1])
        # print("Side corners:", side1, side2)
        corners = [cur, side1, corner, side2]
        # print("All corners:", corners)
        ok = True
        for k in range(4):
            if not ok:
                break
            for l in range(n):
                inter = point_line_intersect(corners[k - 1], corners[k], points[l - 1], points[l])
                if inter is None:
                    continue
                if inter == corners[k - 1] or inter == corners[k]:
                    continue
                if inter == points[l] and not inside_rectangle(*corners, point=points[l - 1]):
                    continue
                if inter == points[l - 1] and not inside_rectangle(*corners, point=points[l]):
                    continue
                ok = False
                # print("NOT OK HERE:", )
                # print("Collision corners:", corners[k - 1], corners[k])
                # print("Collision  points:", points[l - 1], points[l])
                # print("Collision:", inter)
                break
        
        if not ok:
            # print("NOT OK")
            continue
        # print("Increasing!!!")
        maxi = max(maxi, (abs(points[i][0] - points[j][0]) + 1) * (abs(points[i][1] - points[j][1]) + 1))


print(maxi)