import heapq

with open('input.txt','r') as file:
    arr = list(file.read().split())

freq = {}
for s in arr:
    key = int(s)
    if key not in freq:
        freq[key] = 0
    freq[key] += 1

pq = []
heapq.heapify(pq)
for key in freq:
    heapq.heappush(pq,(-freq[key],key))
ans = 1
for _ in range(3):
    _, key = heapq.heappop(pq)
    ans *= key
print(ans)