from math import gcd


def add(coeffs, name, value):
    total = coeffs.get(name, 0) + value
    if total:
        coeffs[name] = total
    else:
        coeffs.pop(name, None)

def parse_line(line):
    # simple 
    if " is at " in line:
        name, coord = line.split(" is at ")
        x, y = coord.split(",")
        return {name: 1}, int(x), int(y)
    # between
    if " is between " in line:
        name, pair = line.split(" is between ")
        a, b = pair.split(" and ")
        coeffs = {}
        add(coeffs, name, 2)
        add(coeffs, a, -1)
        add(coeffs, b, -1)
        return coeffs, 0, 0 

    # "<name> is +dx,+dy from <other>"
    name, _, delta, _, other = line.split()
    dx, dy = delta.split(",")
    coeffs = {}
    add(coeffs, name, 1)
    add(coeffs, other, -1)
    return coeffs, int(dx), int(dy)


def process_input(filename):
    # create equations, lhs is dict of coeffs, rhs is (x,y)
    with open(filename) as f:
        lines = f.read().strip().splitlines()
    return [parse_line(line) for line in lines if line.strip()]


def solve(equations, target="X"):
    pivots = reduce(equations)
    row, x, y = pivots[target]
    coeff = row[target]
    return x/coeff, y/coeff

def reduce(equations):
    # eliminate until we have pivots for all variables
    pivots = {}
    for row, x, y in equations:
        row, x, y = simplify(row, x, y)
        print(row, x, y)
        while row:
            pivot = min(row)
            if pivot in pivots:
                prow, px, py = pivots[pivot]
                row, x, y = eliminate(row, x, y, prow, px, py, pivot)
            else:
                pivots[pivot] = (row, x, y)
                break
    return pivots

def simplify(row, x, y):
    # simplify row and rhs by their gcd
    divisor = gcd(x, y, *row.values())
    if divisor > 1:
        row = {name: c // divisor for name, c in row.items()}
        x, y = x // divisor, y // divisor
    return row, x, y

def eliminate(row, x, y, other, ox, oy, column):
    """pivot * (row, x, y) - row[column] * (other, ox, oy).

    Aim to eliminate column
    """
    factor = row[column]
    pivot = other[column]
    result = {name: pivot * coeff for name, coeff in row.items()}
    for name, coeff in other.items():
        add(result, name, -factor * coeff)
    return simplify(result, pivot * x - factor * ox, pivot * y - factor * oy)


if __name__ == '__main__':
    filename = 'input.txt'
    target = 'X'

    # filename = 'tests/input1.txt'
    # target = 'SHOVEL'
    input = process_input(filename)
    x, y = solve(input, target)
    print(f"{target} is at {x},{y}")