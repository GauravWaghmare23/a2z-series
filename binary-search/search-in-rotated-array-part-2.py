nums = [4, 5, 6, 7, 0, 1, 2]
target = 0

low, high = 0, len(nums) - 1
ans = -1

while low <= high:
    mid = low + (high - low) // 2

    if nums[mid] == target:
        print(True)
    
    if nums[low] == nums[mid] == nums[high]:
        low += 1
        high -= 1
        continue
    
    # left half is sorted
    if nums[low] <= nums[mid]:
        if nums[low] <= target < nums[mid]:
            high = mid - 1
        else:
            low = mid + 1 
            
    # right half is sorted
    else:
        if nums[mid] < target <= nums[high]:
            low = mid + 1 
        else:
            high = mid - 1

print(False) 