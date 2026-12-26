lenght_arr = int(input())
arr = []
for i in range(lenght_arr):
    num = int(input())
    arr.append(num)
k = int(input())

def canWePlace(stalls,distance,cows):
    last = stalls[0]
    count_cows = 1
    for i in range(1,len(stalls)):
        if stalls[i] - last >= distance:
            count_cows += 1
            last = stalls[i]
            
    return count_cows >= cows

low,high = min(arr),max(arr)

while low <= high:
    
    mid = low + (high - low) // 2
    
    if canWePlace(arr,mid,k):
        low = mid + 1
    else:
        high = mid - 1
        
print(high)