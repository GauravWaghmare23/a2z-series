nums = [-1, 0, 1, 2, -1, -4, 3, -2]
target = 0

## brute force

# res = []

# for i in range(len(nums)):
#     for j in range(i+1, len(nums)):
#         for k in range(j+1, len(nums)):
#             if nums[i] + nums[j] + nums[k] == 0:
#                 triplet = sorted([nums[i],nums[j],nums[k]])
#                 if triplet not in res:
#                     res.append(triplet)

# print(res)


## better approach : Hashing

# res = set()

# for i in range(len(nums)):
#     seen = set()
#     for j in range(i+1, len(nums)):
#         complement = target -(nums[i] + nums[j])
#         if complement in seen:
#             triplet = tuple(sorted([complement,nums[i],nums[j]]))
#             res.add(triplet)
#         seen.add(nums[j])
        
# print(list(res))
        
## optimal approach : two pointers + sorting

nums.sort()
res = []

for i in range(len(nums)):
    if(i > 0 and nums[i] == nums[i-1]):
        continue
    j = i + 1
    k = len(nums) - 1
    while j < k:
        sum = nums[i] + nums[j] + nums[k]
        if sum < 0:
            j += 1
        elif sum > 0:
            k -= 1
        else:
            res.append([nums[i],nums[j],nums[k]])
            j += 1
            k -= 1
            while j < k and nums[j] == nums[j-1]:
                j += 1
            while j < k and nums[k] == nums[k+1]:
                k -= 1

print(res)
            
                