with open('input.txt', 'r') as f:
    s = f.read()
pat = "roygbv"

s = 'r' + s

counts = {}
for c in s:
    if c not in counts:
        counts[c] = 0
    counts[c] += 1
news = []
for c in "rvbgyo":
    if c not in counts:
        continue
    news.append(c * counts[c])
s = "".join(news)
ans = 0
for i in range(1, len(s)):
    target = s[i]
    source = s[i-1]
    tIdx = pat.find(target)
    sIdx = pat.find(source)
    dist = tIdx - sIdx
    if dist <= 0:
        dist += 6
    ans += dist
print(ans)