#Topic: Tuple & Dictionary
Guests = {"Ahmadi": 2, "Bagheri": 4, "Mortazavi": 5, "Hosseini": 3, "Mahmoodi": 4}

while True:
    x = list(input().split())
    if x[0] == "End":
        break
    elif x[0] not in Guests:
        print("Motasefane Shoma Davat Nistid!")
    elif x[0] in Guests:
        if int(x[1]) > Guests[x[0]]:
            print("Tedade Afrade Davat Shode Kamtar Ast!")
        else:
            print("Khosh Amadid!")