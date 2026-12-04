#Topic: Sorting and Searching
n, q = map(int, input().split())
a = list(map(int, input().split()))
key = []

def linearSearch(arr , size , key):
	for i in range (size):
		if arr[i] == key:
			return 1
	return 0

for i in range(q):
	m = input().split()
	key.append(int(m[1]))

for j in range(q):
    print(linearSearch(a, n, key[j]))


