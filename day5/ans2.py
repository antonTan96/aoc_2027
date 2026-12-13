def numToList(num):
    if not num:
        return [0]
    ans = []
    while num:
        ans.append(num % 10)
        num = num // 10
    ans.reverse()
    return ans

def listToNum(arr):
    return sum(map(lambda s : pow(10,(len(arr)-1-s[0])) * s[1],enumerate(arr)))

def intToOct(num):
    if not num:
        return [0]
    ans = []
    exponent = 0
    while pow(8,exponent) <= num:
        exponent+=1
    exponent -= 1
    while exponent >=0:
        ans.append(num // pow(8,exponent))
        num = num % pow(8,exponent)
        exponent -= 1
    return ans

operations = [
    lambda x: list(map(lambda y:  9 if y == 1 else y, x)),
    lambda x: list(map(lambda y:  7 if y == 0 else y, x)),
    lambda x: [0] if len(x) == 1 else x[:len(x) - 1],
    lambda x: numToList(listToNum(x) * 6),
    lambda x: numToList(listToNum(x) * 9),
    lambda x: x+[9],
    lambda x: x+[2],
    lambda x: intToOct(listToNum(x)),
    lambda x: numToList(listToNum(x) // 3),
]
seen = set()
seen.add(0)
level = [0]
while level:
    nextLevel = []
    for num in level:
        for op in operations:
            candidate = listToNum(op(numToList(num)))
            if candidate >= 10000 or candidate in seen:
                continue
            seen.add(candidate)
            nextLevel.append(candidate)
    level = nextLevel
print(sum(seen))