arr = [1, 2, 3, 4]
k = 2

# brute force : dictionary

# hashset = {}
# miss = 0
# for i in range(1,max(arr)+k+1):
#     if i not in arr:
#         miss+=1
#         hashset[miss] = i
        
#         if miss == k:
#             break
        
# print(hashset[k])

# better : hashset

# hashset = set(arr)
# miss = 0

# for i in range(1, max(arr) + k + 1):
#     if i not in hashset:
#         miss += 1

#         if miss == k:
#             print(i)
#             break
        
        
# optimal : binary search


low,high = 0, len(arr) - 1

while low <= high:
    mid = low + (high - low) // 2
    missing = arr[mid] - (mid + 1)
    if missing < k:
        low = mid + 1
    else:
        high = mid - 1
        
print(low+k)