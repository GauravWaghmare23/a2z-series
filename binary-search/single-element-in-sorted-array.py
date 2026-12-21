
nums = [1, 1, 2, 3, 3, 4, 4, 8, 8]

# brute force approach

# def singleElement(arr):
#     for i in range(len(arr)):
#         if i == 0:
#             if arr[i] != arr[i + 1]:
#                 return arr[i]

#         elif i == len(arr) - 1:
#             if arr[i] != arr[i - 1]:
#                 return arr[i]

#         else:
#             if arr[i] != arr[i + 1] and arr[i] != arr[i - 1]:
#                 return arr[i]



# optimal approach

def singleElement(arr):
    n = len(arr)
    if n == 1:
        return arr[0]
    if arr[0] != arr[1]:
        return arr[0]
    if arr[n-1] != arr[n-2]:
        return arr[n-1]
    
    low,high = 1,n-2
    
    while low <= high:
        mid = low + (high - low) // 2
        if arr[mid] != arr[mid - 1] and arr[mid] != arr[mid + 1]:
            return arr[mid]
        elif mid % 2 == 0:
            if arr[mid] == arr[mid + 1]:
                low = mid + 1
            else:
                high = mid - 1
        else:
            if arr[mid] == arr[mid - 1]:
                low = mid + 1
            else:
                high = mid - 1
    return -1
    
print(f"Single element: {singleElement(nums)}")
