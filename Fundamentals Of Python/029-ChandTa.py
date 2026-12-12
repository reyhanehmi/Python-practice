#Topic: Tuple & Dictionary
x = list(input())
print(x)

keys = [".", "?", "!", ",", "/", "-", "+"]
character = dict.fromkeys(keys, 0)

for i in x:
    if i in character:
        character[i] += 1

print(character)
