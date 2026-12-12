#Topic: Tuple & Dictionary

En_Num = {1: "One", 2: "Two", 3: "Three", 4: "Four", 5: "Five"}
Fr_Num = {1: "Un", 2: "Deux", 3: "Trois", 4: "Quatre", 5: "Cinq"}

while True:
    x = input()
    if x == "End":
        break

    x = x.split()
    Z = int(x[0])

    if x[1] == "En":
        print(En_Num[Z])
    elif x[1] == "Fr":
        print(Fr_Num[Z])
