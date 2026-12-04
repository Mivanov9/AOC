input = []
solution = 0
with open('test.txt', 'r') as file:
    lines = file.readlines()
    for line in lines:
        input.append(line.strip())

for bank in input:
    lv = max(bank[:len(bank) - 1])
    li = bank.index(lv) + 1
    hv = max(bank[li:])
    solution += int(lv + hv)

print(solution)