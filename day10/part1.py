"""
1. BFS for all robots
2. each have it's own seen so they don't revisit past cells
3.

meta = {(r,c): {seen: {}}}

"""

from collections import deque

DIRS = [(1, 0), (0, 1), (-1, 0), (0, -1)]


class SearchCrystal:
    def __init__(self):
        self.GRIDS = []

    def process_input(self, filename):
        with open(filename) as f:
            GRID = []
            for line in f:
                if line.strip() != "":
                    chars = [c for c in line.strip()]
                    GRID.append(chars)
                else:
                    # start new
                    self.GRIDS.append(GRID)
                    GRID = []
            self.GRIDS.append(GRID)

    def find_robots(self, GRID, NROWS, NCOLS):
        robots = set()
        shelters = set()
        for r in range(NROWS):
            for c in range(NCOLS):
                if GRID[r][c] == "@":
                    robots.add((r, c))
                elif GRID[r][c] == "S":
                    shelters.add((r, c))
        return robots, shelters

    def is_valid(self, GRID, r, c, seen):
        if GRID[r][c] != "#" and (r, c) not in seen:
            return True

    def bfs(self, GRID, robots, shelters):
        meta = {}
        for robot in robots:
            meta[robot] = {"seen": set(), "q": deque([robot]), "count": None}

        cnt = 1
        while True:
            for robot, m in meta.items():
                if m["count"] is not None:
                    continue
                for _ in range(len(m["q"])):
                    r0, c0 = m["q"].popleft()
                    m["seen"].add((r0, c0))
                    for dr, dc in DIRS:
                        r1, c1 = r0 + dr, c0 + dc
                        if self.is_valid(GRID, r1, c1, m["seen"]):
                            # print(cnt, robot, r1, c1, "valid!", shelters)
                            if (r1, c1) in shelters:
                                m["count"] = cnt
                                shelters.remove((r1, c1))
                                break
                            else:
                                m["q"].append((r1, c1))
                                m["seen"].add((r1, c1))
            cnt += 1
            if all(m["count"] for m in meta.values()):
                break
        return [m["count"] for m in meta.values()]

    def process_grid(self, GRID):
        NROWS, NCOLS = len(GRID), len(GRID[0])
        robots, shelters = self.find_robots(GRID, NROWS, NCOLS)
        counts = self.bfs(GRID, robots, shelters)
        return counts

    def run(self):
        product = 1
        for GRID in self.GRIDS:
            counts = self.process_grid(GRID)
            product *= sum(counts)
        print(product)

if __name__ == "__main__":
    sc = SearchCrystal()
    # sc.process_input("tests/input1.txt")
    sc.process_input("input.txt")
    sc.run()
