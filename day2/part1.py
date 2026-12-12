'''
if repeated char(i.e rr) -> +6 steps
for all other chars, need ti identify the diff

encode with idx
r -> 0
o -> 1
y -> 2
g -> 3
b -> 4
v -> 5


we can get the code 
let's say we are moving from a to b
b + 6 - 1 % 6
'''
code = 'roygbv'

with open ('input.txt', 'r') as f:
    data = f.read()

def get_steps(input):
    prev = 'r'
    steps = 0
    for c in input:
        steps += (code.index(c) + 6 - code.index(prev)) % 6 if c != prev else 6
        prev = c
    print(f'{input} will move {steps} steps')

get_steps('roygbv')
get_steps('vbgyor')
get_steps('vvvvvv')
get_steps(data)

'''
roygbv will move 11 steps
vbgyor will move 30 steps
vvvvvv will move 35 steps
"data" will move 3697 steps
'''