
import time

nums = [3, 2, 3, 1, 3, 2, 2, 1, 2, 2, 4, 2]

# Brute Force

start = time.perf_counter()

res = []

for i in range(len(nums)):
    if nums[i] in res:
        continue

    count = 0

    for j in range(len(nums)):
        if nums[i] == nums[j]:
            count += 1

    if count > len(nums) // 3:
        res.append(nums[i])

end = time.perf_counter()

print("Brute Force:", res)
print(f"Time taken: {(end - start) * 1000:.6f} ms")


# Better Approach: HashMap

newStart = time.perf_counter()

freq = {}
newRes = []

for num in nums:
    freq[num] = freq.get(num, 0) + 1

for key, value in freq.items():
    if value > len(nums) // 3:
        newRes.append(key)

newEnd = time.perf_counter()

print("HashMap:", newRes)
print(f"Time taken: {(newEnd - newStart) * 1000:.6f} ms")
