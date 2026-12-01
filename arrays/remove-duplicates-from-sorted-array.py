nums = [0,0,1,1,1,2,2,3,3,4]

# seen = set()
# result = []

# for i in range(len(nums)):
#     if nums[i] not in seen:
#         seen.add(nums[i])
#         result.append(nums[i])
        
# for i in range(len(result)):
#         nums[i] = result[i]
    
# print(len(result))
# print(nums)

k = 1

for i in range(1,len(nums)):
    if nums[i] != nums[k-1]:
        nums[k] = nums[i]
        k += 1

print(k)
print(nums[:k])

