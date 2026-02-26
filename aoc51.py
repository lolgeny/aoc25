i = open("aoc51.txt").readlines()
d = 50
n = 0
for x in i:
    old = d
    for _ in range(int(x[1:])):
        d +=  -1 if x[0] == 'L' else 1
        if d % 100 == 0:
            n+=1
        # n += abs(d // 100 - old // 100)
        # if d % 100 == 0 and x[0] == 'L': n += 1
print(n)