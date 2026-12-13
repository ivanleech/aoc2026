def process_input(file):
    longline = ''
    with open(file, "r") as f:
        for line in f:
            longline += line.strip()
    print(longline)
    return longline


def get_shortest(line):
    # ??bg?v??
    N = len(line)
    for i in range(1, N+1):
        start = 0
        slots = ["?"] * i
        conflict = False
        while start <= N:
            end = start + i
            bucket = line[start:end]
            slots_to_check = min(i, len(bucket))
            for j in range(slots_to_check):
                # print(f"{i=}, {j=}, {start=}, {end=}, {N=}, {slots=}, {bucket=}")
                if slots[j] != "?" and bucket[j] != "?" and slots[j] != bucket[j]:
                    conflict = True
                    # print(f"conflict at {i=}, {j=}, {slots[j]=}, {bucket[j]=}, {line[start:end]}")
                else:
                    if bucket[j] != '?':
                        slots[j] = bucket[j]
            if conflict:
                break
            start = end
        if not conflict:
            return i

def get_total(lines):
    total = 0
    for line in lines:
        total += get_shortest(line)
    return total



print(get_shortest(process_input("tests/input0.txt")))
print(get_shortest(process_input("tests/input1.txt")))
print(get_shortest(process_input("tests/input2.txt")))
print(get_shortest(process_input("tests/input3.txt")))
print(get_shortest(process_input("input.txt")))