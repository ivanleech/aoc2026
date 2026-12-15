'''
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
'''
class PasswordSolver:
    def __init__(self):
        self.input = self._process_input('input.txt')

    def _process_input(self, file):
        with open(file, "r") as f:
            seed = f.readline().split()[1]
            start = int(f.readline().split()[2])
            length = int(f.readline().split()[2])
        return (seed, start, length)

    def run(self):
        seed, start, length = self.input
        l = [c for c in seed]
        N = start + length
        
        step = 0
        
        for step in range(14142136):
            # print(f'{step=}, {l}')
            print(f'{step=}, {len(l)=}')
            slice = l[step: step*2+1].copy()
            l.extend(slice[::-1])
        print(f'{step=}, {len(l)=}', ''.join(l))
        return ''.join(l[start-1: start+length-1])



password_solver = PasswordSolver()
print(password_solver.run())
