nums = [10, 20, 30, 40, 50, 60, 70, 80]
target = 150

hashmap = {}

for i in range(len(nums)):
    check = target - nums[i]
    
    if check in hashmap:
        print(i,hashmap[check])
    else:
        hashmap[nums[i]] = i


