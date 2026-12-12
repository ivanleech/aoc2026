"""
CNN
some convolution method might be faster?

greedily have to search through all possible squares
recursion??

for each cell, i will fix it as top left, and keep expanding to check if treesqaures exist, until it cannot be expanded futher.
repeat for all cells
"""


def process_input(file):
    grid = []
    with open(file, "r") as f:
        # write lines into GRIDS
        for line in f:
            grid.append(line.strip())
    return grid


def count_squares(input):
    NROWS, NCOLS = len(input), len(input[0])

    total = 0
    for r in range(NROWS):
        for c in range(NCOLS):
            for n in range(1, min(NROWS - r, NCOLS - c)):
                if is_square(r, c, n, input):
                    total += 1
    print(f"{input=}, {total=}")


def is_square(r, c, n, grid):
    top_left = (r, c)
    top_right = (r, c + n)
    btm_left = (r + n, c)
    btm_right = (r + n, c + n)
    for r1, c1 in [top_left, top_right, btm_left, btm_right]:
        if grid[r1][c1] != "#":
            return False
    return True


count_squares(process_input('tests/input1.txt'))
count_squares(process_input('tests/input2.txt'))
count_squares(process_input('tests/input3.txt'))
count_squares(process_input('tests/input4.txt'))
count_squares(process_input('input.txt'))