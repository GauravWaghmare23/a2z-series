numRows = 5

arr = []

for i in range(numRows):
    arr.append([])
    for j in range(i+1):
        if j == 0 or i == j:
            arr[i].append(1)
        else:
            arr[i].append(arr[i-1][j-1]+arr[i-1][j])
    
print(arr[4])
            