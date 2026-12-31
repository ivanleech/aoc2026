"""
if cmp false -> can add directly to q
get output from op -> if true. can add to q

"""

import logging
from collections import deque

# disable loggin of debug. 
logging.basicConfig(level=logging.INFO, format="%(message)s")


def process_input(filename):
    lines = []
    with open(filename, "r") as f:
        for line in f:
            lines.append(line.strip())
    return lines


lines = process_input('tests/input1.txt')
# lines = process_input("input.txt")
# count = 0

q = deque([2026])
for count, l in enumerate(lines[::-1]):
    rhs = l.split("=")[1]
    #logging.debug(f"\n{count=} {q=}")
    print(f'b4, {count=}, {len(q)=}')
    # q = deque(list(set(q)))
    # print(f'after, {count=}, {len(q)=}')
    for _ in range(len(q)):
        e = q.popleft()
        #logging.debug(f"{e=}, {l=}, {q=}")

        if "if" in rhs:
            left, right = rhs.split("if")
            x, op, y = left.split()
            a, cmp, b = right.split()
            #logging.debug(l, "|", x, op, y, a, cmp, b)
            if a == "acc" and cmp == "<":
                b = int(b)
                if e >= b:
                    q.append(e)
                if x == "acc" and op == "+":
                    out = e - int(y)
                    #logging.debug(f"1, in: {e}, out: {out}, y: {y}, {l=}")
                    if out < b:
                        q.append(out)
                        # #logging.debug(f'{out} is appended')
                elif x == "acc" and op == "-":
                    out = e + int(y)
                    #logging.debug(f"2, in: {e}, out: {out}, y: {y}, {l=}")
                    if out < b:
                        q.append(out)
                        # #logging.debug(f'{out} is appended')
                elif y == "acc" and op == "+":
                    out = e - int(x)
                    #logging.debug(f"3, in: {e}, out: {out}, x: {x}, {l=}")
                    if out < b:
                        q.append(out)
                        # #logging.debug(f'{out} is appended')
                elif y == "acc" and op == "-":
                    out = int(x) - e
                    #logging.debug(f"4, in: {e}, out: {out}, x: {x}, {l=}")
                    if out < b:
                        q.append(out)
                        #logging.debug(f"{out} is appended")

            if a == "acc" and cmp == ">":
                b = int(b)
                if e <= b:
                    q.append(e)
                if x == "acc" and op == "+":
                    out = e - int(y)
                    #logging.debug(f"5, in: {e}, out: {out}, y: {y}, {l=}")
                    if out > b:
                        q.append(out)
                        #logging.debug(f"{out} is appended")
                elif x == "acc" and op == "-":
                    out = e + int(y)
                    #logging.debug(f"6, in: {e}, out: {out}, y: {y}, {l=}")
                    if out > b:
                        q.append(out)
                        #logging.debug(f"{out} is appended")
                elif y == "acc" and op == "+":
                    out = e - int(x)
                    #logging.debug(f"7, in: {e}, out: {out}, x: {x}, {l=}")
                    if out > b:
                        q.append(out)
                        #logging.debug(f"{out} is appended")
                elif y == "acc" and op == "-":
                    out = int(x) - e
                    #logging.debug(f"8, in: {e}, out: {out}, x: {x}, {l=}")
                    if out > b:
                        q.append(out)
                        #logging.debug(f"{out} is appended")

            if b == "acc" and cmp == ">":
                a = int(a)
                if a <= e:
                    q.append(e)
                if x == "acc" and op == "+":
                    out = e - int(y)
                    #logging.debug(f"9, in: {e}, out: {out}, y: {y}, {l=}")
                    if a > out:
                        q.append(out)
                        #logging.debug(f"{out} is appended")
                elif x == "acc" and op == "-":
                    out = e + int(y)
                    #logging.debug(f"10, in: {e}, out: {out}, y: {y}, {l=}")
                    if a > out:
                        q.append(out)
                        #logging.debug(f"{out} is appended")
                elif y == "acc" and op == "+":
                    out = e - int(x)
                    #logging.debug(f"11, in: {e}, out: {out}, x: {x}, {l=}")
                    if a > out:
                        q.append(out)
                        #logging.debug(f"{out} is appended")
                elif y == "acc" and op == "-":
                    out = int(x) - e
                    #logging.debug(f"12, in: {e}, out: {out}, x: {x}, {l=}")
                    if a > out:
                        q.append(out)
                        #logging.debug(f"{out} is appended")

            if b == "acc" and cmp == "<":
                a = int(a)
                if a >= e:
                    q.append(e)
                if x == "acc" and op == "+":
                    out = e - int(y)
                    #logging.debug(f"13, in: {e}, out: {out}, y: {y}, {l=}")
                    if a < out:
                        q.append(out)
                        #logging.debug(f"{out} is appended")
                elif x == "acc" and op == "-":
                    out = e + int(y)
                    #logging.debug(f"14, in: {e}, out: {out}, y: {y}, {l=}")
                    if a < out:
                        q.append(out)
                        #logging.debug(f"{out} is appended")
                elif y == "acc" and op == "+":
                    out = e - int(x)
                    #logging.debug(f"15, in: {e}, out: {out}, x: {x}, {l=}")
                    if a < out:
                        q.append(out)
                        #logging.debug(f"{out} is appended")
                elif y == "acc" and op == "-":
                    out = int(x) - e
                    #logging.debug(f"16, in: {e}, out: {out}, x: {x}, {l=}")
                    if a < out:
                        q.append(out)
                        #logging.debug(f"{out} is appended")

        else:
            x, op, y = rhs.split()
            if x == "acc" and op == "+":
                #logging.debug(f"17, in: {e}, out: {e - int(y)}, y: {y}, {l=}")
                q.append(e - int(y))
            elif x == "acc" and op == "-":
                #logging.debug(f"18, in: {e}, out: {e + int(y)}, y: {y}, {l=}")
                q.append(e + int(y))
            elif y == "acc" and op == "+":
                #logging.debug(f"19, in: {e}, out: {e - int(x)}, x: {x}, {l=}")
                q.append(e - int(x))
            elif y == "acc" and op == "-":
                #logging.debug(f"20, in: {e}, out: {int(x) - e}, x: {x}, {l=}")
                q.append(int(x) - e)

        #logging.debug(f"inner out: {q=}")
        #logging.debug("---")
    #logging.debug(f"out: {sorted(q)=}")

# logging.debug(len(out))
print(len(q))
