with open('input.txt', 'r') as f:
    s = f.read()
pat = "roygbv"

s = 'r' + s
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