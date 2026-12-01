nums = [3,0,1]

l = len(nums)

excepted = l*(l+1)//2
total = 0

for i in range(l):
    total += nums[i]
    
print(excepted-total)