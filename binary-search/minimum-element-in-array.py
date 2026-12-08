nums = [4, 5, 6, 7, 0, 1, 2]

low, high = 0, len(nums) - 1
minimum = float('+inf')

while low <= high:
    mid = low + (high - low) // 2
    # left half is sorted
    if nums[low] <= nums[mid]:
        minimum = min(minimum,nums[low])
        low = mid + 1
    # right half is sorted
    else:
         minimum = min(minimum,nums[mid])
         high = mid - 1
    
print(minimum)