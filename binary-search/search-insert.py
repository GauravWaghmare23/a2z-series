nums = [1, 3, 5, 6]
target = 2

low, high = 0, len(nums) - 1

while low <= high:
    mid = low + (high - low) // 2
    if nums[mid] < target:
        low = mid + 1
    else:
        high = mid - 1

print(low)