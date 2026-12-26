weights = [1, 2, 3, 1, 1]
days = 4
    
def minimumDaysToShipPackage(nums,capacity,days):
    total_weight = 0
    day = 1
    for weight in nums:
        total_weight += weight
        if total_weight > capacity:
            day += 1
            total_weight = weight
    return day <= days
    
# brute force
    
# for i in range(1,sum_of_weights):
#     if minimumDaysToShipPackage(weights,i,days):
#         print(f"Minimum days to ship package : {i}")
#         break


low,high = max(weights),sum(weights)
ans = 0
while low <= high:
    mid = low+(high-low)//2
    if minimumDaysToShipPackage(weights,mid,days):
        ans = mid
        high = mid - 1
    else:
        low = mid + 1
print(f"Minimum days to ship package : {ans}")