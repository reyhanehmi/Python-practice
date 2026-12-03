#Topic: Sorting and Searching
a = list(map(int, input().split()))

count = {}

for i in a:
    if i in count:
        count[i] += 1
    else:
        count[i] = 1

max_count = max(count.values())
answer = min(x for x in count if count[x] == max_count)

print(answer, max_count)