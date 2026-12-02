# Given an array nums of size n, return the majority element.

# The majority element is the element that appears more than ⌊n / 2⌋ times. You may assume that the majority element always exists in the array.

## brute force

nums = [2, 2, 1, 1, 1, 2, 2]

ans = 0

for i in range(len(nums)):
    number = nums[i]
    count = 0
    for j in range(len(nums)):
        if nums[j] == number:
            count += 1

    if count > len(nums)//2:
        ans = nums[i]
        
print(ans)


# better

## boyer-moore voting algorithm

nums = [2, 2, 1, 1, 1, 2, 2]

frequency = 0
candidate = 0

for i in range(len(nums)):
    if frequency == 0:
        candidate = nums[i]
    
    if candidate == nums[i]:
        frequency += 1
    else:
        frequency -= 1
    
print(candidate)


## optimal solution

nums = [3, 3, 3, 2, 2, 3, 1, 3, 4, 3, 3, 2, 3, 3, 5, 3, 3]

hashset = {}

for i in range(len(nums)):
    
    if nums[i] in hashset:
        hashset[nums[i]] += 1
    else:
        hashset[nums[i]] = 1

for num,count in hashset.items():
    if count > len(nums)//2:
        print(num)
        break



