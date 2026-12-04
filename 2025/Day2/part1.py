input = []
solution = 0
with open('input.txt', 'r') as file:
    input = file.read().split(',')

for ranges in input:
    low, high = ranges.split('-')
    for i in range(int(low), int(high) + 1):
        s = str(i)
        mid = len(s) // 2
        if (s[:mid] == s[mid:]):
            solution += i

print(solution)