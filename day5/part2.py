"""
6 cases to handle
1. /
2. *
3. bksp
4. oct
5. ->
6. num as-is

"""

from collections import deque
from math import floor


def process_input(file):
    with open(file, "r") as f:
        buttons = f.read().split()
        buttons = [button.strip("[").strip("]") for button in buttons]
    return buttons


def div(num, button):
    factor = int(button.strip("/"))
    return floor(num / factor)


def mul(num, button):
    factor = int(button.strip("*"))
    return num * factor


def change(num, button):
    x, y = button.split("->")
    num_lst = list(str(num))
    for i in range(len(num_lst)):
        if num_lst[i] == str(x):
            num_lst[i] = str(y)
    return int("".join(num_lst))


def oct(num):
    output = []
    while num:
        num, rem = num // 8, num % 8
        output.append(str(rem))
    return int(''.join(output[::-1])) if output else 0


def press(num, button):
    if button.startswith("/"):
        output = div(num, button)
    elif button.startswith("*"):
        output = mul(num, button)
    elif button == "bksp":
        output = num // 10
    elif button == "oct":
        output = oct(num)
    elif "->" in button:
        output = change(num, button)
    else:
        output = num * 10 + int(button) if num != 0 else int(button)
    # print(f"input: {num=}, {button=}, {output=}")
    return output if output <= 9999 else num


def run(buttons):
    q = deque([0])
    while True:
        prev = q.copy()
        seen = set()
        for _ in range(len(q)):
            num = q.popleft()
            for button in buttons:
                output = press(num, button)
                if output not in seen:
                    seen.add(output)
                    q.append(output)
        if prev == q:
            break
    print(f'sum: {sum(q)}')
    return q


run(process_input("tests/input1.txt"))
run(process_input("input.txt"))