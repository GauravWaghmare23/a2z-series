nums = [1, 2, 1, 3, 5, 6, 4]

# brute force approach

# for i in range(len(nums)):
#     if (
#         (i == 0 or nums[i - 1] < nums[i])
#         and
#         (i == len(nums) - 1 or nums[i] > nums[i + 1])
#     ):
#         print(i)
        
# optimal approach : binary search

n = len(nums)
low, high = 0, n - 1

while low < high:
    mid = low + (high - low) // 2

    if nums[mid] < nums[mid + 1]:
        low = mid + 1
    else:
        high = mid

print(f"Peak element is {nums[low]} at index {low}")

