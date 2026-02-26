inp = [x.strip() for x in open("aoc57.txt").readlines()]
n = len(inp[0])
beams = [1 if inp[0][i] == 'S' else 0 for i in range(n)]
splits = 0
for l in inp:
    new_beams = [0 for _ in range(n)]
    for i in range(n):
        if l[i] == '.':
            new_beams[i] += beams[i]
        else:
            new_beams[i-1] += beams[i]
            new_beams[i+1] += beams[i]
            if beams[i] > 0: splits += 1
    beams = new_beams
print(sum(beams))
# print(splits)