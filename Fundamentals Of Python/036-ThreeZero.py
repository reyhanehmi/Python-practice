#Topic: Recursive Function
n = int(input())

def zero(n):
    if n < 3:
        return 2**n
    else:
        return zero(n - 1) + zero(n - 2) + zero(n - 3)

print(zero(n))