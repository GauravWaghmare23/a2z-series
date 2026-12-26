import math

nums = [44, 22, 33, 11, 1]
threshold = 5

# brute force

# def possible(arr, divisor, threshold):
#     total_sum = 0
#     for i in arr:
#         total_sum += math.ceil(i/divisor)
#     if total_sum <= threshold:
#         return True
#     else:
#         return False
    
# for i in range(min(nums),max(nums)+1):
#     if possible(nums,i,threshold):
#         print(i)
#         break

# optimal : binary search

def possible(arr, divisor, threshold):
    total_sum = 0
    for i in arr:
        total_sum += math.ceil(i/divisor)
    if total_sum <= threshold:
        return True
    else:
        return False
    
low,high = 1, max(nums) + 1

while low <= high:
    
    mid = low + (high - low) // 2
    
    if possible(nums,mid,threshold):
        high = mid - 1
    else:
        low = mid + 1
        
print(low)