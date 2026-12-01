nums = [3, 4, 5, 1, 2]

count = 0
n = len(nums)

for i in range(n):
    if nums[i] > nums[(i + 1) % n]:
        count += 1

print(count <= 1)