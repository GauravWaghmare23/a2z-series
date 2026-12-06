n = 10
r = 3

res = 1

for i in range(r):
    res = res * (n - i)
    res = res // (i + 1)
    
print(res)