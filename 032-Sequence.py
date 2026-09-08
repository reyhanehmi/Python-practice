#Topic: Recursive Function
def Sequence(n):
    if n == 0:
        return 5
    elif (n % 2) == 0:
        return Sequence(n - 1) - 21
    else:
        return Sequence(n - 1) * Sequence(n - 1)

n = int(input())
print(Sequence(n))