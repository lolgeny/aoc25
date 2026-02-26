foo = [x.splitlines() for x in "\n".join(map(lambda y: y.strip(), open("aoc55.txt").readlines())).split("\n\n")]
# print(foo)
[a, b] = foo
ranges = []
for l in a:
    [i, j] = list(map(int, l.split("-")))
    ranges.append((i,j))
    
changed = False
while True:
    for i in range(len(ranges)-1):
        (ia, ja) = ranges[i]
        (ib, jb) = ranges[i+1]
        if ja < ib: continue
        changed = True
        if jb < ia:
            (ranges[i], ranges[i+1]) = (ranges[i+1], ranges[i])
            break
        ranges.remove((ib, jb))
        ranges[i] = (min(ia, ib), max(ja, jb))
        break
    if not changed: break
    changed = False
# total = 0
# for l in b:
#     x = int(l)
#     for (i,j) in ranges:
#         if i <= x <= j:
#             total += 1
#             break
    
        
print(sum(j-i+1 for (i,j) in ranges))