nums = [2, 0, 2, 1, 1, 0]

# brute force

# n = len(nums)

# for i in range(n):
#     for j in range(n - i - 1):
#         if nums[j] > nums[j + 1]:
#             nums[j], nums[j + 1] = nums[j + 1], nums[j]

# print(nums)




# better solution

# zero = 0
# one = 0
# two = 0

# for i in range(len(nums)):
#     if nums[i] == 0:
#         zero += 1
#     elif nums[i] == 1:
#         one += 1
#     else:
#         two += 1

# i = 0

# for j in range(zero):
#     nums[i] = 0
#     i += 1

# for k in range(one):
#     nums[i] = 1
#     i += 1

# for l in range(two):
#     nums[i] = 2
#     i += 1

# print(nums)



# optimal solution

def swap(arr, i, j):
    arr[i], arr[j] = arr[j], arr[i]

mid = 0
low = 0
high = len(nums) - 1    

while mid <= high:

    if nums[mid] == 0:
        swap(nums,mid,low)
        low += 1
        mid += 1
    elif nums[mid] == 1:
        mid += 1
    else:
        swap(nums,mid,high)
        high -= 1

print(nums)