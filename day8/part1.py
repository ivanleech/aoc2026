'''
seed will be propagated somehow. can we tell which seed will be in N

01234 0 21 432 
abcde a cb edc ca 
 

'''
class PasswordSolver:
    def __init__(self):
        self.input = self._process_input('tests/input1.txt')

    def _process_input(self, file):
        with open(file, "r") as f:
            seed = f.readline().split()[1]
            start = int(f.readline().split()[2]) + 100000000000000
            length = int(f.readline().split()[2])
        return (seed, start, length)

    def run(self):
        seed, start, length = self.input
        l = [c for c in seed]
        N = start + length
        
        step = 0
        
        while len(l) <= N:
            print(f'{len(l)=}')
            slice = l[step: step*2+1].copy()
            l.extend(slice[::-1])
            step+=1
        return ''.join(l[start-1: start+length-1])



password_solver = PasswordSolver()
print(password_solver.run())
