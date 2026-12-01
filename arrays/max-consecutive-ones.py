nums = [1, 0, 1, 1, 0, 1, 0, 1, 1, 1, 1, 0, 0, 1]

result = 0
maxCurrent = 0

for i in range(len(nums)):
    if nums[i] == 1:
        maxCurrent += 1
    else:
        if result < maxCurrent:
            result = maxCurrent
        maxCurrent = 0
        
result = max(result,maxCurrent)
        
print(result)