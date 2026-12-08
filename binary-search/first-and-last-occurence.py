nums = [5, 7, 7, 8, 8, 10]
target = 8
ans = [-1,-1]

low, high = 0, len(nums) - 1
while low <= high:
    mid = low + (high - low) // 2
    if nums[mid] < target:
        low = mid + 1
    else:
        high = mid - 1
    
if low < len(nums) and nums[low] == target:
    ans[0] = low
    low, high = 0, len(nums) - 1
    while low <= high:
        mid = low + (high - low) // 2
        if nums[mid] <= target:
            low = mid + 1
        else:
            high = mid - 1
    ans[1] = low - 1
print(ans)