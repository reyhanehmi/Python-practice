#Topic: Sorting and Searching
n = int(input())
stu = list(map(int, input().split()))

for i in range(1, n + 1):
    if i in stu:
        continue
    else:
        print(i)

