inp = [list(x.strip()) for x in open("aoc54.txt").readlines()]
removed = 0
while True:
    delta_removed = 0
    accessible = set()
    for r in range(len(inp)):
        for c in range(len(inp[0])):
            if inp[r][c] == '.': continue
            adj = set()
            for (dx, dy) in [(-1,-1),(-1,0),(-1,1),(0,-1),(0,1),(1,-1),(1,0),(1,1)]:
                a = r+dx
                b = c+dy
                if 0 <= a < len(inp) and 0 <= b < len(inp[0]) and inp[a][b] == '@':
                    adj.add((a,b))
            if len(adj) < 4:
                # print("Good forklift at ", r, c, "giving", adj)
                # accessible = accessible.union(adj)
                accessible.add((r,c))
    for (x, y) in accessible:
        inp[x][y] = '.'
        delta_removed += 1
    if delta_removed == 0: break
    removed += delta_removed
print(removed)
# for r in range(len(inp)):
#     for c in range(len(inp[0])):
#         if (r, c) in accessible: print('x', end='')
#         else: print(inp[r][c], end='')
#     print()