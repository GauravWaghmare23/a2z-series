nums = [3, 3, 6, 1]

largest = float('-inf')

for num in nums:
    if largest <= num:
        largest = num
        
print(largest)