program = ""
count = 0
pos = 0
path = "roygbv"
with open('input2.txt', 'r') as file:
    program = file.read().strip()
for c in program:
    pos = pos + 1
    while c != path[pos % 6]:
        pos = pos + 1
print(pos)

