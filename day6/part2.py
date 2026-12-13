"""
identify the 4 corners.

4 corners -> 2 connections
sides -> 3 connections


4 corners connect to side -> use side to identify link to next corner to identify the midpoint


after we identify sides. we can iterate to find the next layer

"""

from collections import defaultdict


def process_input(file):
    adj_list = defaultdict(set)
    with open(file, "r") as f:
        for line in f:
            node, neighbors = line.strip().split("-")
            neighbors = neighbors.split(",")
            for neighbor in neighbors:
                adj_list[node].add(neighbor)
                adj_list[neighbor].add(node)
    return adj_list


def find_side(corner, adj_list, count_node):
    """
    find 1 side of the square. from 1 corner to the other corner
    """
    side = [corner]
    seen = {corner}
    cur = corner
    found_corner = False
    while not found_corner:
        for neighbor in adj_list[cur]:
            # print(f'{cur=}, {neighbor=}')

            # found corner
            if neighbor not in seen and neighbor in count_node[2]:
                side.append(neighbor)
                found_corner = True
                break
            # found next side
            elif neighbor not in seen and neighbor in count_node[3]:
                side.append(neighbor)
                cur = neighbor
                seen.add(cur)
                break
    return side


def find_next_row(row, adj_list, seen):
    next_row = []
    for c in row:
        for neighbor in adj_list[c]:
            if neighbor not in seen:
                seen.add(neighbor)
                next_row.append(neighbor)
                break
    return next_row


def run(adj_list):
    ROWS = []
    SEEN = set()
    count_node = defaultdict(set)
    for node, neighbors in adj_list.items():
        count = len(neighbors)
        count_node[count].add(node)

    corners = count_node[2]
    corner = next(iter(corners))
    row = find_side(corner, adj_list, count_node)
    ROWS.append(row)
    SEEN.update(row)
  

    N = len(row)
    for _ in range(N):
        next_row = find_next_row(row, adj_list, SEEN)
        row = next_row
        ROWS.append(row)
        SEEN.update(row)

    # find mid
    # mid = N //2
    # print(ROWS[mid][mid])
    # for i, row in enumerate(ROWS):
    #     print(i, row)

    for r in range(N):
        for c in range(N):
            if ROWS[r][c] in ['1', '2', '3', '2026']:
                print(f'{r=}, {c=}, {ROWS[r][c]=}')

    '''
    1: (13,4) -> (47,30)
    2: (31,33) -> (29,59)
    3: (4,9) -> (56,36)
    2026: (29,12) -> ??
    '''

# adj_list = process_input('tests/input1.txt')
adj_list = process_input("input.txt")
run(adj_list)
