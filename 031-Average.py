#Topic: Tuple & Dictionary
student = {}

while True:
    x = list(input().split())

    if x[0] == "End":
        break

    student[x[0]] = float(x[1])

val = list(student.values())
sum = 0
stu = len(val)
for i in range(stu):
    sum = sum + val[i]
ave = sum/stu

best_students = []
sum_best = 0
for key,value in student.items():
    if value >= ave:
        best_students.append(key)
        sum_best = sum_best + value
average = sum_best/len(best_students)

print(best_students)
print(average)