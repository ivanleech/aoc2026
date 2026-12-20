"""
01
13
25
37

n(n+1)/2 = 100000000000060
what is n?
n = 14142135.623735158
14142136


steps: covers
0: 8
1: 9
2: 10-11
3: 12-14


0:5
1:6
2:7-8
3:9-11
4:12-15
5:16-20
"""

from collections import deque


class PasswordSolver:
    def __init__(self):
        self.input = self._process_input("input.txt")

    def _process_input(self, file):
        with open(file, "r") as f:
            seed = f.readline().split()[1]
            start = int(f.readline().split()[2])
            length = int(f.readline().split()[2])
        return (seed, start, length)

    def run(self):
        seed, start, length = self.input
        l = deque([c for c in seed])
        step=1
        for _ in range(100000):
            x, l = l[:step], l[step:]
            l += x[::-1]

        
        return "".join(l[start - 1 : start + length - 1])


password_solver = PasswordSolver()
print(password_solver.run())
