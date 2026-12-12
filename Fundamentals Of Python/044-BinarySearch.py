#Topic: Sorting and Searching
n , q = map(int, input().split())
a = list(map(int, input().split()))
key = []

def BinarySearch(arr , x , key):
	if arr[-1] == key:
		return 1
	if arr[-1] < key:
		return 0
	low = -1
	high = x -1
	
	while high - low > 1:
		middle = (low + high) // 2
		if arr[middle] <= key:
			low = middle
		else:
			high = middle
	if arr[low] == key:
		return 1
	return 0

for i in range(q):
	m = input().split()
	key.append(int(m[1]))

for j in range(q):
    print(BinarySearch(a, n, key[j]))