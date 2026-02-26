import cvxpy as cp
import numpy as np
import z3
inp = open("aoc5a.txt").readlines()
total = 0

def dbg(x):
    print(x)
    return x

def part1():
    def parse_button(b, n):
        indices = [int(x) for x in b[1:-1].split(",")]
        s = ['0' for _ in range(n)]
        for i in indices:
            s[i] = '1'
        return int("".join(s), 2)
    for l in inp:
        parts = l.strip().split(' ')
        target = parts[0][1:-1]
        n = len(target)
        buttons = [parse_button(b, n) for b in parts[1:-1]]
        target_k = int(target.replace('.', '0').replace('#', '1'), 2)
        optima = [None for _ in range(2**n)]
        optima[0] = 0
        
        while True:
            changed = False
            
            for b in buttons:
                for o in range(2**n):
                    if optima[o] is not None and (optima[o ^ b] is None or optima[o ^ b] > optima[o] + 1):
                        optima[o ^ b] = optima[o] + 1
                        changed = True
            
            if not changed: break
        total += optima[target_k]
    print(total)

def part2():
    global total, inp
    def parse_button(b, n):
        indices = [int(x) for x in b[1:-1].split(",")]
        return indices
    for l in inp:
        parts = l.strip().split(' ')
        jolts = [int(x) for x in parts[-1][1:-1].split(',')]
        n = len(jolts)
        buttons = [parse_button(b, n) for b in parts[1:-1]]
        # optima = {tuple([0 for _ in range(n)]): 0}
        
        # pi = cp.Variable(len(buttons), integer=True)
        # constraints = [pi >= 0]
        # for i in range(n):
        #     constraints.append(cp.sum([pi[j] for j in range(len(buttons)) if i in buttons[j]]) == jolts[i])
        # obj = cp.Minimize(0)#cp.sum(pi))
        # prob = cp.Problem(obj, constraints)
        # prob.solve()
        # score = sum(pi[i].value for i in range(len(buttons)))
        
        pis = z3.IntVector('pi', len(buttons))
        s = z3.Optimize()
        s.add(pis[i] >= 0 for i in range(len(buttons)))
        for i in range(n):
            s.add(z3.Sum([pis[j] for j in range(len(buttons)) if i in buttons[j]]) == jolts[i])
        score = None
        # print("Iterating")
        # while True:
        #     # print("current score", score)
        #     c = s.check()
        #     if c.r == -1:
        #         break
        #     m = s.model()
        #     k = m.eval(z3.Sum(pis)).as_long()
        #     score = k
        #     s.add(z3.Sum(pis) < k)
        s.minimize(z3.Sum(pis))
        s.check()
        score = s.model().eval(z3.Sum(pis)).as_long()
        
        total += score
    print(total)
    
part2()