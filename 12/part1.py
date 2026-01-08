import sys
lines = [line.replace(":", "") for line in sys.stdin.read().split('\n')]

lines = lines[30:]

tot = 0

for line in lines:
    words = line.split()
    W, H = map(int, words[0].split("x"))
    W //= 3
    H //= 3
    num_shapes = sum(map(int, words[1:]))
    if num_shapes <= W * H:
        tot += 1


print(tot)