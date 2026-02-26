from scipy.cluster.hierarchy import DisjointSet

n = 1000
def parse(p):
    parts = [int(x) for x in p.strip().split(",")]
    return (parts[0], parts[1], parts[2])

points = [parse(x) for x in open("aoc58.txt").readlines()]
groups = DisjointSet()
for p in range(len(points)):
    groups.add(p)
    
def dist(a,b):
    return (a[0]-b[0])**2 + (a[1]-b[1])**2 + (a[2]-b[2])**2
    
distances = [(dist(points[i], points[j]), i, j) for j in range(len(points)) for i in range(len(points)) if i < j]
distances.sort(key = lambda x: x[0])

# connected = 0
i = 0
# while connected < n-1:
# for i in range(n):
while True:
    # print(groups.subsets())
    (_, a, b) = distances[i]
    if not groups.connected(a, b):
        groups.merge(a, b)
        if groups.subset_size(a) == len(points):
            print(points[a][0]*points[b][0])
            break
        # connected += 1
    i += 1

print("final", groups.subsets())

sizes = reversed(sorted(len(x) for x in groups.subsets()))
# print(list(sizes))
p = next(sizes) * next(sizes) * next(sizes)
print(p)