arr = [10,0,0,20,44,0,45]
n = arr.count(0)
print(n)
while 0 in arr:
    arr.remove(0)
print(arr)
c=[0]*n+arr
print(c)
c = arr + [0]*n
print(c)