import sys
import scipy.optimize
import numpy as np
from math import log2
lines = [line for line in sys.stdin.read().split('\n')]
itr = iter(lines)
INP = lambda: next(itr)

def solve(buttons: list[int], joltage: list[int]):
    n_buttons = len(buttons)
    n_machines = len(joltage)
    
    A_eq = np.array(buttons).T
    b_eq = np.array(joltage)
    c = np.ones(n_buttons)

    res = scipy.optimize.linprog(c=c, A_eq=A_eq, b_eq=b_eq, integrality=1, method="highs")
    press = res.x
    return np.sum(press)

tot = 0
for line in lines:
    words = line.split()
    joltage = list(map(int, words[-1][1:-1].split(",")))
    buttons_code = words[1:-1]
    buttons = []
    n_machines = len(joltage)
    for button_code in buttons_code:
        nums = list(map(int, button_code[1:-1].split(",")))
        button = [0] * n_machines
        for num in nums:
            button[num] = 1
        buttons.append(button)
    tot += solve(buttons, joltage)


print(tot)