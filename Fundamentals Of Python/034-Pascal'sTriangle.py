#Topic: Recursive Function
def triangle(i, j):
    if j == 0:
        return 1
    elif j == i:
        return 1
    else:
        return triangle(i - 1,j - 1) + triangle(i - 1,j)

n = int(input())
for i in range(n):
    for j in range(i + 1):
        print(triangle(i, j), end=" ")
    print()