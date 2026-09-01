#Topic: Tuple & Dictionary
x = list(input().split())

game = {}
for i in range(len(x)):
    game[x[i]] = 0

while True:
    x = list(input().split())
    if x[0] == "End":
        break
    
    else:
        y = game[x[0]] + int(x[1])
        game[x[0]] = y

value_list = list(game.values())
value = max(value_list)
for key,val in game.items():
    if val == value:
        print(key)



