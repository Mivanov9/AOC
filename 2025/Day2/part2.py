import textwrap

input = []
solution = 0
with open('input.txt', 'r') as file:
    input = file.read().split(',')

for ranges in input:
    low, high = ranges.split('-')
    for i in range(int(low), int(high) + 1):
        s = str(i)
        for l in range(1, len(s)):
            parts = textwrap.wrap(s, l)
            if (len(set(parts)) == 1):
                solution += i
                break

print(solution)