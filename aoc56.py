import functools

# inp = [list(filter(lambda n: n != "", x.strip().split(" "))) for x in open("aoc56.txt").readlines()]
inp = [x for x in open("aoc56.txt").readlines()]
total = 0
# for c in range(len(inp[0])):
    # ns = [int(x[c].strip()) for x in inp[:-1]]
    # op = inp[-1][c]
    # res = sum(ns) if op == '+' else functools.reduce(lambda a, b: a*b, ns, 1)
    # total += res
    
ns = []
for c in reversed(range(len(inp[0])-1)):
    digits = [int(x[c]) for x in inp[:-1] if x[c] != " "]
    op = inp[-1][c]
    n = functools.reduce(lambda a, b: 10*a + b, digits, 0)
    if n > 0:
        ns.append(n)
    print(ns)
    if op == "+":
        total += sum(ns)
        print("+", sum(ns))
        ns = []
    elif op == "*":
        total += functools.reduce(lambda a, b: a*b, ns, 1)
        print("*", functools.reduce(lambda a, b: a*b, ns, 1))
        ns = []
    
print(total)