import math

piles = [3, 6, 7, 11]
h = 8

def reqTime(piles:list, hour: int):
    total_hrs = 0

    for pile in piles:
        total_hrs += math.ceil(pile / hour)

    return total_hrs


for i in range(1, max(piles) + 1):
    if reqTime(piles, i) <= h:
        print(i)
        break