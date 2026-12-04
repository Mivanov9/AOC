input = []
solution = 0
with open('input.txt', 'r') as file:
    lines = file.readlines()
    for line in lines:
        input.append(line.strip())

for bank in input:
    print(bank)
    nums = []
    li = 0
    for i in range(11, -1, -1):
        # print(i)
        # print(bank[li:len(bank) - i])
        bankEnu = list(enumerate(bank))
        t, lv = max(bankEnu[li:len(bank) - i], key=lambda x: x[1])
        nums.append(lv)
        # li = bank.index(lv) + 1
        li = t + 1
        print(t)
    print(nums)
    solution += int("".join(nums))
    # lv = max(bank[:len(bank) - 1])
    # li = bank.index(lv) + 1
    # hv = max(bank[li:])
    # solution += int(lv + hv)

print(solution)