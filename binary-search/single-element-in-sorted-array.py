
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

def singleElement(nums):
    pass

print(f"Single element: {singleElement(nums)}")
