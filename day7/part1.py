"""
DFS from SHOVEL

let's try class

is at
is between
is xx from



backtracking?
"""

from dataclasses import dataclass
from functools import lru_cache


@dataclass
class Coordinate:
    x: int
    y: int

    def __str__(self):
        return f"({self.x}, {self.y})"


class Shovel:
    def __init__(self):
        self.loc = {}

    def _process_line(self, line):
        if "is at" in line:
            node, coord = line.split(" is at ")
            x, y = coord.split(",")
            self.loc[node] = Coordinate(int(x), int(y))
        elif "is between" in line:
            node, others = line.split(" is between ")
            other1, other2 = others.split(" and ")
            self.loc[node] = (other1, other2)
        else:
            elements = line.split()
            node, coord, other = elements[0], elements[2], elements[4]
            x, y = coord.split(",")
            self.loc[node] = (Coordinate(int(x), int(y)), other)

    def process_input(self, file):
        with open(file, "r") as f:
            for line in f:
                self._process_line(line.strip())

    @lru_cache()
    def get_coord(self, node):
        try:
            if isinstance(self.loc[node], Coordinate):
                print(f'{node=}, {self.loc[node]=}')
                return self.loc[node]
            a, b = self.loc[node]

            # between case
            if not isinstance(a, Coordinate):
                # print(f"{node=}, {a=}, {b=}")
                coord1 = self.get_coord(a)
                coord2 = self.get_coord(b)
                coord = Coordinate((coord1.x + coord2.x) / 2, (coord1.y + coord2.y) / 2)
                self.loc[node] = coord
                print(f'{node=}, {self.loc[node]=}')
                return coord

            # from case
            if isinstance(a, Coordinate):
                coord1 = self.get_coord(b)
                # print(f"{a=}, {b=}, {coord1=}")
                dx, dy = a.x, a.y
                coord = Coordinate(coord1.x + dx, coord1.y + dy)
                self.loc[node] = coord
                print(f'{node=}, {self.loc[node]=}')
                return coord
        except KeyError:
            print(f"KeyError: {node} not found in loc")
            return None

    def run(self):
        coord = self.get_coord("SHOVEL")
        print(coord)


shovel = Shovel()
# shovel.process_input("tests/input1.txt")
shovel.process_input("input.txt")

# for k, v in shovel.loc.items():
#     print(k, v)
# print('--')
shovel.run()
print('--')
for k, v in shovel.loc.items():
    print(k, v)
