"""
DFS from SHOVEL

let's try class

is at
is between
is xx from



backtracking?
"""

import logging
import time
from collections import defaultdict, deque
from dataclasses import dataclass
from pathlib import Path

log_file = Path(__file__).with_suffix(".log")
logging.basicConfig(
    level=logging.DEBUG,
    format="%(asctime)s %(levelname)-8s %(message)s",
    handlers=[
        logging.FileHandler(log_file, mode="w", encoding="utf-8"),
        logging.StreamHandler(),
    ],
)
logger = logging.getLogger(__name__)


@dataclass(frozen=True)
class Coordinate:
    x: int
    y: int

    def __str__(self):
        return f"({self.x}, {self.y})"


class Shovel:
    def __init__(self):
        self.loc = defaultdict(list)  # actual coordinates
        self.adj_list = defaultdict(list)  # how node a connects to node b
        self.similar = defaultdict(list)
        self.similar_dict = defaultdict(set)
        self.similar_dict_seen = set()
        self.seen = set()

    def _form_similar_dict(self):
        for v in self.similar.values():
            if len(v) >= 2:
                for node in v:
                    others = [n for n in v if n != node]
                    for n in others:
                        self.similar_dict[node].add(n)

        # for v in self.similar.values():
        #     if len(v) >= 2:
        #         for node in v:
        #             self.similar_dict[node] = v.copy()
        #             self.similar_dict[node].remove(node)

    def _process_line(self, line):
        if "is at" in line:
            node, coord = line.split(" is at ")
            x, y = coord.split(",")
            self.loc[node] = Coordinate(int(x), int(y))
        elif "is between" in line:
            node, others = line.split(" is between ")
            other1, other2 = others.split(" and ")
            self.adj_list[node].append(((other1, other2), "between"))
            self.adj_list[other1].append(((node, other2), "between_extrapolate"))
            self.adj_list[other2].append(((node, other1), "between_extrapolate"))

            self.similar[((other1, other2), "between")].append(node)
            self.similar[((node, other2), "between_extrapolate")].append(other1)
            self.similar[((node, other1), "between_extrapolate")].append(other2)
        else:
            elements = line.split()
            node, coord, other = elements[0], elements[2], elements[4]
            x, y = coord.split(",")
            self.adj_list[node].append((other, (Coordinate(int(x), int(y)))))
            self.adj_list[other].append((node, (Coordinate(-int(x), -int(y)))))

            self.similar[(other, (Coordinate(int(x), int(y))))].append(node)
            self.similar[(node, (Coordinate(-int(x), -int(y))))].append(other)

    def process_input(self, file):
        with open(file, "r") as f:
            for line in f:
                self._process_line(line.strip())

    def get_coord(self, node, visiting=None):
        if visiting is None:
            visiting = set()

        logger.debug("get coord: node=%r", node)
        if node in self.loc:
            return self.loc[node]

        if node in visiting:
            return
        visiting.add(node)
        # if node in self.seen:
        #     return
        # self.seen.add(node)
        try:
            if node in self.similar_dict:
                logger.debug("in similar ----------------------------------------> %s is similar to %s", node, self.similar_dict[node])
                for neighbor in self.similar_dict[node]:
                    self.get_coord(neighbor, visiting)

            for neighbors, method in self.adj_list[node]:
                if isinstance(method, Coordinate):
                    n1 = neighbors
                    coord1 = self.get_coord(n1, visiting)
                    if coord1:
                        dx, dy = method.x, method.y
                        coord = Coordinate(coord1.x + dx, coord1.y + dy)
                        self.add_to_q(node, coord)
                        logger.debug(f"from: {n1=} {coord1=} FOUND {node=} {coord=} {method=}")
                        return coord
                elif method == "between":
                    n1, n2 = neighbors
                    coord1, coord2 = self.get_coord(n1, visiting), self.get_coord(n2, visiting)
                    if coord1 and coord2:
                        coord = Coordinate((coord1.x + coord2.x) / 2, (coord1.y + coord2.y) / 2)
                        self.add_to_q(node, coord)
                        logger.debug(f"between: {n1=} {coord1=} {n2=} {coord2=} FOUND {node=} {coord=}")
                        return coord
                elif method == "between_extrapolate":
                    n1, n2 = neighbors
                    coord1, coord2 = self.get_coord(n1, visiting), self.get_coord(n2, visiting)
                    if coord1 and coord2:
                        logger.debug("between_extrapolate: %s %s", coord1, coord2)
                        dx = coord2.x - coord1.x
                        dy = coord2.y - coord1.y
                        coord = Coordinate(2 * coord1.x - coord2.x, 2 * coord1.y - coord2.y)
                        self.add_to_q(node, coord)
                        logger.debug(f"between_extrapolate: {n1=} {coord1=} {n2=} {coord2=} FOUND {node=} {coord=}")
                        return coord
        finally:
            visiting.discard(node)

    def add_to_q(self, n, coord):
        if coord:
            self.loc[n] = coord
            if n in self.similar_dict:
                for neighbor in self.similar_dict[n]:
                    self.loc[neighbor] = coord

    def run(self):
        self._form_similar_dict()
        coord = self.get_coord("BT")
        logger.info("--end--")
        logger.info("result: %s", coord)
        # for k, v in self.loc.items():
        #     logger.info(f"{k}, {v}")
        # print("--")

        # for k, v in self.adj_list.items():
        #     print(k, v)
        # print("--")

        # for k, v in self.similar.items():
        #     if len(v) >= 2:
        #         print(k, v)
        # print("--")

        # print(f"{self.q=}")
        # while self.q:
        #     node = self.q.popleft()
        #     for neighbors, method in self.adj_list[node]:
        #         if isinstance(neighbors, tuple):
        #             n1, n2 = neighbors
        #             if n1 not in self.loc:
        #                 coord1 = self.get_coord(n1)
        #                 self.add_to_q(n1, coord1)
        #             if n2 not in self.loc:
        #                 coord2 = self.get_coord(n2)
        #                 self.add_to_q(n2, coord2)
        #         else:
        #             n1 = neighbors
        #             if n1 not in self.loc:
        #                 coord1 = self.get_coord(n1)
        #                 self.add_to_q(n1, coord1)

        # for k, v in self.loc.items():
        #     print(k, v)
        # print("--")

        # for k, v in self.adj_list.items():
        #     print(k, v)
        # print("--")
        # time.sleep(1)
        # coord = self.get_coord("SHOVEL")
        # print(coord)


shovel = Shovel()
shovel.process_input("input.txt")
shovel.run()
