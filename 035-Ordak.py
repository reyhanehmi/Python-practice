#Topic: Recursive Function
n = int(input())
def ordak(n):
    if n == 1:
        return 1
    elif n % 2 == 0:
        return 2 * ordak(n / 2) - 1
    elif n % 2 == 1:
        return 2 * ordak((n - 1) / 2) + 1

print(ordak(n))