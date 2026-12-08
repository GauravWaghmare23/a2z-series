nums = [-1, 0, 3, 5, 9, 12]
target = 9

low,high = 0,len(nums)-1

while low <= high:
    mid = low + (high-low) // 2
    if nums[mid] == target:
        print("Index : ",mid)
        break
    elif nums[mid] < target:
        low = mid + 1
    else:
        high = mid -1
        