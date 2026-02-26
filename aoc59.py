import itertools

def parse(p):
    parts = p.strip().split(',')
    return (int(parts[0]), int(parts[1]))

points = [parse(p) for p in open("aoc59.txt").readlines()]

def area(a, b):
    return (abs(a[0]-b[0])+1)*(abs(a[1]-b[1])+1)

# print(max(map(lambda x: area(x[0],x[1]), itertools.product(points, points))))

def range_overlaps(i, j, k, l):
    return i <= l and k <= j

best = 0
for ai in range(len(points)):
    for bi in range(ai):
        (a,b) = (points[ai], points[bi])
        ar = area(a, b)
        if ar <= best: continue
        (x0, x1) = (min(a[0],b[0]), max(a[0],b[0]))
        (y0, y1) = (min(a[1],b[1]), max(a[1],b[1]))
        valid = True
        for i in range(len(points)):
            # clockwise?
            l1 = points[i]
            l2 = points[(i+1) % len(points)]
            if l1[0] == l2[0]: # vertical
                if x0 < l1[0] < x1 and range_overlaps(y0, y1, min(l1[1], l2[1]), max(l1[1], l2[1])):
                    valid = False; break
            else:
                if y0 < l1[1] < y1 and range_overlaps(x0, x1, min(l1[0], l2[0]), max(l1[0], l2[0])):
                    valid = False; break
        if valid:
            best = ar
print(best)