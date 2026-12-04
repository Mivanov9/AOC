input = []
solution = 0
with open('test.txt', 'r') as file:
    lines = file.readlines()
    for line in lines:
        input.append(line.strip())

for x, line in enumerate(input):
    for y, tile in enumerate(line):
        count = 0
        if(tile != '@'):
            continue
        for i in range(-1, 2):
            for j in range(-1, 2):
                if(i == 0 and j == 0):
                    continue
                tileX = x + i
                tileY = y + j
                if (tileX > 0 and tileX < len(input) and tileY > 0 and tileY < len(line)):
                    if (input[tileX][tileY] == '@'):
                        count += 1
        print(count)
        if count < 4:
            solution += 1


print(solution)