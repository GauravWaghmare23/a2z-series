nums = [4, 1, 2, 1, 2]

seen = set()

for i in range(len(nums)):
    if nums[i] in seen:
        seen.remove(nums[i])
    elif nums[i] not in seen:
        seen.add(nums[i])

print(seen.pop())