nums = [8, 8, 7, 6, 5]

largest = float('-inf')
secondLargest = float('-inf')


for num in nums:
    if largest < num:
        secondLargest = largest
        largest = num
    elif num < largest and num > secondLargest:
        secondLargest = num
        
print(f"Largest : {largest}")
print(f"second largest : {secondLargest}")