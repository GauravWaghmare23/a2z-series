l = int(input())
arr = []
for i in range(l):
	arr.append(int(input()))
target = int(input())

def lowerBound(nums,target):
	low = 0
	high = len(nums) - 1
	while low <= high:
		mid = low+(high-low)//2
		if nums[mid] < target:
			low = mid + 1
		else:
			high = mid - 1
	return low

def upperBound(nums,target):
	low = 0
	high = len(nums) - 1
	while low <= high:
		mid = low+(high-low)//2
		if nums[mid] <= target:
			low = mid + 1
		else:
			high = mid - 1
	return low

print(f"Target : {target}")
print(f"Occurences : {upperBound(arr,target) - lowerBound(arr,target)}")

