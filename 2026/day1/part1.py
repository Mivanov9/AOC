m = {}
with open('input.txt', 'r') as file:
    for line in file:
        m[line] = m.get(line, 0) + 1
m_sorted = dict(sorted(m.items(),key=lambda item : item[1] ))
print(m_sorted)


