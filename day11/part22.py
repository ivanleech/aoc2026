def normalize(intervals):
    """Merge overlapping intervals."""
    if not intervals:
        return []
    intervals.sort()
    merged = [list(intervals[0])]
    for lo, hi in intervals[1:]:
        last = merged[-1]
        if lo <= last[1] + 1:
            last[1] = max(last[1], hi)
        else:
            merged.append([lo, hi])
    return [(lo, hi) for lo, hi in merged]


def intersect(intervals, lo2, hi2):
    res = []
    for lo, hi in intervals:
        lo3 = max(lo, lo2)
        hi3 = min(hi, hi2)
        if lo3 <= hi3:
            res.append((lo3, hi3))
    return res


def shift(intervals, k):
    return [(lo + k, hi + k) for lo, hi in intervals]


def reflect(intervals, c):
    # x -> c - x maps [lo, hi] to [c-hi, c-lo]
    return normalize([(c - hi, c - lo) for lo, hi in intervals])


NEG_INF = -(10**30)
POS_INF = 10**30


def inverse_expr(intervals, x, op, y):
    """Either shift or reflect"""
    if x == "acc" and op == "+":
        # acc_out = acc_in + y  =>  acc_in = acc_out - y
        return shift(intervals, -int(y))
    if y == "acc" and op == "-":
        # acc_out = x - acc_in  =>  acc_in = x - acc_out
        return reflect(intervals, int(x))
    if x == "acc" and op == "-":
        # acc_out = acc_in - y  =>  acc_in = acc_out + y
        return shift(intervals, int(y))
    if y == "acc" and op == "+":
        # acc_out = x + acc_in  =>  acc_in = acc_out - x
        return shift(intervals, -int(x))


def apply_inverse(intervals, rhs):
    """Given possible post-state intervals, return possible pre-state intervals."""
    rhs = rhs.strip()
    if "if" in rhs:
        left, cond = rhs.split("if")
        x, op, y = left.split()
        a, cmp, b = cond.split()
        b = int(b)
        inv = inverse_expr(intervals, x, op, y)

        if a == "acc" and cmp == "<":
            # condition is true when acc_in < b
            false_part = intersect(intervals, b, POS_INF)      
            true_part = intersect(inv, NEG_INF, b - 1)          
        elif a == "acc" and cmp == ">":
            # condition is true when acc_in > b
            false_part = intersect(intervals, NEG_INF, b)
            true_part = intersect(inv, b + 1, POS_INF)
        elif b == "acc" and cmp == ">":
            # a > acc_in  <=>  acc_in < a
            false_part = intersect(intervals, int(a), POS_INF)
            true_part = intersect(inv, NEG_INF, int(a) - 1)
        elif b == "acc" and cmp == "<":
            # a < acc_in  <=>  acc_in > a
            false_part = intersect(intervals, NEG_INF, int(a))
            true_part = intersect(inv, int(a) + 1, POS_INF)
        return normalize(false_part + true_part)

    x, op, y = rhs.split()
    return normalize(inverse_expr(intervals, x, op, y))


def process_input(filename):
    with open(filename, "r") as f:
        return [line.strip() for line in f if line.strip()]


def solve(lines, target=2026):
    intervals = [(target, target)]
    for line in lines[::-1]:
        rhs = line.split("=", 1)[1]
        intervals = apply_inverse(intervals, rhs)
    return sum(hi - lo + 1 for lo, hi in intervals), intervals


if __name__ == "__main__":
    '''
    aim to handle ranges instead of individual values
    lo to hi
    '''

    # lines = process_input('tests/input1.txt')
    lines = process_input('input.txt')
    count, _ = solve(lines, target=2026)
    print(count)
