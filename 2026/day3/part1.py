m = {}
with open('input.txt', 'r') as file:
       m = [list(line.strip()) for line in file] 
width = len(m)
hight = len(m[0])
print(m)
count = 0
for x, row in enumerate(m):
    for y, n in enumerate(row):
        if n == '#':
            for ry, r in enumerate(row[y+1:]):
                if r == '#':
                    print(row)
                    print(row[y+1:])
                    print(y)
                    print(ry)
                    spacing = ry + 1
                    print(spacing)
                    print(x+spacing)
                    print(y + ry)
                    xSpace = m[x+spacing][y] if x+spacing < width else '.'
                    rxSpace = m[x+spacing][y + ry + 1] if x+spacing < width else '.'
                    print(xSpace)
                    print(rxSpace)
                    if (xSpace == '#' and rxSpace == '#'):
                        count = count + 1
                        print("tree")

print("count: ")
print(count)

