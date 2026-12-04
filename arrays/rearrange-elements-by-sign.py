n = int(input())

nums = []

for i in range(n):
    nums.append(int(input()))

even = 0
odd = 1

result = [0] * len(nums)

for i in range(len(nums)):
    if nums[i] > 0:
        result[even] = nums[i]
        even += 2
    else:
        result[odd] = nums[i]
        odd += 2

print(result)