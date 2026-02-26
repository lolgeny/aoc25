inp = open("aoc5b.txt").readlines()
nodes = {}
parents = {}
for l in inp:
    parts = l.strip().split(':')
    children = parts[1].strip().split(' ')
    nodes[parts[0]] = children
for n, c in nodes.items():
    for m in c:
        if m not in parents: parents[m] = []
        parents[m].append(n)
node_names = set(nodes.keys()).union(parents.keys())
for n in node_names:
    if n not in nodes: nodes[n] = []
    if n not in parents: parents[n] = []

# kahn
l = []
s = {x for x in node_names if parents[x] == []}
kahn_visited = set()
kahn_parents = {n: p.copy() for n, p in parents.items()}
while len(s) > 0:
    x = s.pop()
    if x in kahn_visited:
        print("hmm")
        continue
    l.append(x)
    kahn_visited.add(x)
    for m in nodes[x]:
        kahn_parents[m].remove(x)
        if len(kahn_parents[m]) == 0:
            s.add(m)
print("topo", l)
        

no_paths = {"svr": 1}
no_paths_visited_fft = {}
no_paths_visited_dac = {}
no_paths_visited_fft_dac = {}
no_paths_visited_dac_fft = {}
# queue = ["you"]
# visited = set()
# while len(queue) > 0:
#     n = queue.pop(0)
#     if n in visited: continue
#     if n in parents and not all(x in visited for x in parents[n]):
#         for p in parents[n]:
#             if p not in visited:
#                 queue.append(p)
#         continue
#     visited.add(n)
#     if n not in no_paths:
#         no_paths[n] = 0
#     if n in parents:
#         for p in parents[n]:
#             no_paths[n] += no_paths[p]
#     if n in nodes:
#         for c in nodes[n]:
#             if c in visited: continue
#             queue.append(c)
#     # print(n, no_paths)
for x in l:
    if x not in no_paths:
        no_paths[x] = sum(no_paths[p] for p in parents[x])
    no_paths_visited_fft[x] = sum(no_paths_visited_fft[p] for p in parents[x])
    no_paths_visited_dac[x] = sum(no_paths_visited_dac[p] for p in parents[x])
    no_paths_visited_fft_dac[x] = sum(no_paths_visited_fft_dac[p] for p in parents[x])
    no_paths_visited_dac_fft[x] = sum(no_paths_visited_dac_fft[p] for p in parents[x])
    if x == "fft":
        no_paths_visited_fft[x] += no_paths[x]
        no_paths_visited_dac_fft[x] += no_paths_visited_dac[x]
    if x == "dac":
        no_paths_visited_dac[x] += no_paths[x]
        no_paths_visited_fft_dac[x] += no_paths_visited_fft[x]
        
print(no_paths)
print(parents)
print(no_paths_visited_fft_dac["out"] + no_paths_visited_dac_fft["out"])