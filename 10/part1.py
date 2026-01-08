import sys
from math import log2
lines = [line for line in sys.stdin.read().split('\n')]
itr = iter(lines)
INP = lambda: next(itr)

def solve(goal: int, buttons: list[int]):
    n = len(buttons)
    mini = 100
    for presses in range(1 << n):
        activated = 0
        num_presses = 0
        while presses > 0:
            button = presses & (-presses)
            presses -= button
            button = int(log2(button))
            activated ^= buttons[button]
            num_presses += 1
        if activated == goal:
            mini = min(mini, num_presses)
    
    return mini

tot = 0

for line in lines:
    words = line.split()
    goal_code = words[0][1:-1]
    goal = 0
    for i in range(len(goal_code)):
        if goal_code[i] == "#":
            goal |= 1 << i
    buttons_code = words[1:]
    buttons = []
    for button_code in buttons_code:
        nums = list(map(int, button_code[1:-1].split(",")))
        b = 0
        for num in nums:
            b |= 1 << num
        buttons.append(b)
    tot += solve(goal, buttons)


print(tot)