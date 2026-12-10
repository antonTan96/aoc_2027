def getCorners(coords, length):
    topLeft = coords
    topRight = (coords[0], coords[1] + length - 1)
    bottomLeft = (coords[0] + length - 1, coords[1])
    bottomRight = (coords[0] + length - 1, coords[1] + length - 1)
    return [topLeft, topRight, bottomLeft, bottomRight]
with open('input.txt', 'r') as f:
    arr = list(f.read().split())

ans = 0
counts = 0
for length in range(2, min(len(arr), len(arr[0]))+1):
    for x, row in enumerate(arr):
        for y, c in enumerate(row):
            if arr[x][y] == '#':
                counts += 1
            if x + length <= len(arr) and y + length <= len(row):
                flag = True
                for X, Y in getCorners((x,y), length):
                    if arr[X][Y] != '#':
                        flag = False
                if flag:
                    ans += 1
print(counts)
print(ans)