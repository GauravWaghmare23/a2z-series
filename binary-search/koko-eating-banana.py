import math

piles = [30, 11, 23, 4, 20]
h = 5

# brute force approach

# def reqTime(piles:list, hour: int):
#     total_hrs = 0

#     for pile in piles:
#         total_hrs += math.ceil(pile / hour)

#     return total_hrs


# for i in range(1, max(piles) + 1):
#     if reqTime(piles, i) <= h:
#         print(i)
#         break

# optimal appraoch : binary search

def reqTime(piles:list, hour: int):
    total_hrs = 0

    for pile in piles:
        total_hrs += math.ceil(pile / hour)

    return total_hrs

low,high = 1,max(piles)+1

while low <= high:
    mid = low + (high - low) // 2
    if reqTime(piles,mid) > h:
        low = mid + 1
    else:
        high = mid - 1
print(low)