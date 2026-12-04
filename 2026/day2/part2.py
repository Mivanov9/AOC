from collections import Counter
program = ""
count = 0
pos = 0
path = "roygbv"
with open('input.txt', 'r') as file:
    program = file.read().strip()
lPath = "rvbgyo"
m = Counter(program)
with open('input2.txt', 'w') as file:
    for c in lPath:
          file.write(c * m.get(c, 0))
# r v b g y o


