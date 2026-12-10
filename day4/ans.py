with open('input.txt', 'r') as f:
    arr = list(f.read().split())
ans = 0
for s in arr:
    for length in range(1, len(s)+1):
        pat = list(s[0:length])
        matched = True
        for start in range(0,len(s), length):
            for i in range(len(pat)):
                if start+i == len(s):
                    break
                if pat[i] != s[start+i] and s[start+i] != '?':
                    if pat[i] == '?':
                        pat[i] = s[start + i]
                    else:
                        matched = False
        if matched:
            print(length)
            ans += length
            break
print(ans)

        