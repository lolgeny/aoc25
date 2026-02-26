inp = open("aoc53.txt").readlines()
total = 0
for l in inp:
    s = 0
    x = -1
    for i in range(12):
        x = max(range(x+1,len(l)-12+i), key=lambda x: int(l[x]))
        s *= 10
        s += int(l[x])
    total += s
    print(s)
print(total)
