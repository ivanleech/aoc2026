from collections import defaultdict


def process_input(filename):
    lines = []
    with open(filename, "r") as f:
        for line in f:
            lines.append(line.strip())
    return lines


def run(lines):
    out = defaultdict(set)
    for output in (412, 415, 416, 421, 422, 423, 424, 429, 430, 433, 438, 441, 442, 447,
                    448, 449, 450, 455, 456, 459, 460, 463, 464, 469, 470, 471, 472, 477,
                    478, 481, 486, 489, 490, 495, 496, 497, 498, 503, 504, 507):
        for i, line in enumerate(lines):
            output = str(output)
            eqn = line.split("=")[1]
            eqn = eqn.replace("acc", output)
            if "if" in eqn:
                acc, cond = eqn.split("if")
                output = str(eval(acc)) if eval(cond) is True else output
            else:
                output = str(eval(eqn))
            print(f"{i}, {output=} {line=}")
            out[i].add(output)
        print(f"final output: {output}\n")
    for k,v in out.items():
        print(f"{k}: {sorted(v)}")
    return output


lines = process_input("tests/input1_og.txt")
# lines = process_input('input.txt')
run(lines)
