#Topic: Recursive Function
def NewFib(n):
    if n <= 2:
        return 1
    return NewFib(n - 1) + NewFib(n - 2)

n = int(input())
sum = 0
for i in range(1, n + 1):
    sum += NewFib(i)

print(sum)