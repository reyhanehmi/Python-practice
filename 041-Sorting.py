#Topic: Sorting and Searching
n = int(input())
id = []
score = []
average = []
number_of_sports = []

for i in range(n):
    id.append(input())
    score.append(list(map(float,input().split())))
    sports = input().split()
    number_of_sports.append(int(sports[0]))
    total = 0
    for j in range(1, len(score[i])):
        total += score[i][j]

    average.append(int(total / score[i][0]))

def compare(x, y):
    if average[x] > average[y]:
        return True
    elif average[x] == average[y]:
        if number_of_sports[x] > number_of_sports[y]:
            return True
    return False

for k in range(n):
    for l in range(n - 1 - k):
        if compare(l + 1, l):
            id[l], id[l + 1] = id[l + 1], id[l]
            average[l], average[l + 1] = average[l + 1], average[l]
            number_of_sports[l], number_of_sports[l+ 1] = number_of_sports[l + 1], number_of_sports[l]

for x in id:
    print(x)

#print(score)
#print(average)
#print(number_of_sports)



