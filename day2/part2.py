'''
greedy

keep repeating same char, then move to the next char with highest steps and repeat


use all r, v, b, g, y, o

'''

from collections import Counter
code = 'roygbv'

with open ('input.txt', 'r') as f:
    data = f.read()

def get_steps(input):
    prev = 'r'
    counter = Counter(input)
    steps = 0
    for c in 'rvbgyo':
        if c not in counter:
            continue
        # initial transition
        steps += (code.index(c) + 6 - code.index(prev)) % 6 if c != prev else 6
        steps += (counter[c] - 1) * 6
        prev = c
    print(f'{input} will move {steps} steps')

get_steps('vrvbvg')
get_steps('groovyyoyo')
get_steps('roygbvroygbvroygbv')
get_steps(data)

'''
vrvbvg will move 33 steps
groovyyoyo will move 55 steps
roygbvroygbvroygbv will move 103 steps
"data" will move 6109 steps
'''