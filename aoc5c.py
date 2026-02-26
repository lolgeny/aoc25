import z3

def rot(grid):
    return [[grid[x][2-y] for x in range(3)] for y in range(3)]
def flip(grid):
    return [[grid[y][2-x] for x in range(3)] for y in range(3)]

def rotflips(gift):
    gift = [[1 if c == '#' else 0 for c in r] for r in gift]
    g1 = gift
    g2 = flip(gift)
    rfs = []
    for _ in range(4):
        rfs += [g1, g2]
        g1 = rot(g1)
        g2 = rot(g2)
    return rfs

inp = "".join(open("aoc5c.txt").readlines())
parts = inp.split("\n\n")
gifts = [x.splitlines()[1:] for x in parts[:-1]]
# print(gifts)
gift_rfs = [rotflips(gift) for gift in gifts]
# for rfs in gift_rfs:
#     for g in rfs:
#         for row in g:
#             print("".join(row))
#         print()
g = len(gifts)
total = 0
idx = 0
for r in parts[-1].splitlines():
    rparts = r.split(" ")
    numparts = rparts[0].split("x")
    w = int(numparts[0])
    h = int(numparts[1][:-1])
    counts = [int(x) for x in rparts[1:]]
    # if w*h >= sum(sum(1 for y in "".join(gifts[i]) if y == '#') * counts[i] for i in range(len(counts))):
        # total += 1
    xs = [z3.IntVector(f'x{i}', counts[i]) for i in range(g)]
    ys = [z3.IntVector(f'y{i}', counts[i]) for i in range(g)]
    fs = [z3.IntVector(f'f{i}', counts[i]) for i in range(g)]
    grid = z3.Array('grid', z3.IntSort(), z3.ArraySort(z3.IntSort(), z3.IntSort()))
    
    s = z3.Solver()
    for i in range(g):
        for j in range(counts[i]):
            s.add(
                0 <= xs[i][j], xs[i][j] < w - 3,
                0 <= ys[i][j], ys[i][j] < h - 3,
                0 <= fs[i][j], fs[i][j] < 8
            )
            for dx in range(3):
                for dy in range(3):
                    x = xs[i][j] + dx
                    y = ys[i][j] + dy
                    for f in range(8):
                        grid = z3.Store(grid,
                            x,
                            z3.Store(
                                grid[x],
                                y,
                                grid[x][y] + z3.If(fs[i][j] == f, gift_rfs[i][f][dy][dx], 0)
                            )
                        )
    
    for x in range(w):
        for y in range(h):
            s.add(grid[x][y] <= 1)
    
    print(idx, ".", w,h,counts)
    idx += 1
    if s.check().r == 1:
        print(">> sat")
        total += 1
    else:
        print(">> unsat")
print(total)