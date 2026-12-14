with open("input.txt" , 'r') as f:
    arr = list(f.read().split())
edges = {}
for edge in arr:
    source = edge.split('-')[0]
    if source not in edges:
        edges[source] = set()
    targets = edge.split('-')[1].split(',')
    for node in targets:
        if node not in edges:
            edges[node] = set()
        edges[source].add(node)
        edges[node].add(source)
start = []
seen = set()
for key in edges:
    if len(edges[key]) == 2:
        start.append(key)
        seen.add(key)
while len(start) > 1:
    nextLevel = []
    for node in start:
        for nextNode in edges[node]:
            if nextNode not in seen:
                seen.add(nextNode)
                nextLevel.append(nextNode)
    start = nextLevel
print(start)
print(len(edges))