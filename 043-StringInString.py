#Topic: Sorting and Searching
s = input()
p = input()
answer = []

for i in range(len(s) - len(p) + 1):
    if s[i: i + len(p)] == p:
        answer.append(i + 1)

print(*answer)