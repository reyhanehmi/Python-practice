#Topic: Recursive Function
n = int(input())
counter = 1

def hanoi(hfrom , to , help , n):
    global counter
    if n == 1:
        print(f"{counter} {hfrom} {to}")
        counter += 1
    else:
        hanoi(hfrom , help , to , n-1)
        print(f"{counter} {hfrom} {to}")
        counter +=1
        hanoi(help , to , hfrom , n-1)

hanoi('A', 'C', 'B', n)