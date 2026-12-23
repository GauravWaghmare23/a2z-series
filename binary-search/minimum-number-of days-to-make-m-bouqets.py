# bloomDay = [1, 10, 3, 10, 2]
# m = 3
# k = 1

# def possible(arr,day,m,k):
#     no_of_bouqets = 0
#     count = 0
#     for i in arr:
#         if i <= day:
#             count += 1
#         else:
#             no_of_bouqets += count//k
#             count = 0
#     no_of_bouqets += count//k
#     if no_of_bouqets >= m:
#         return True
#     else:
#         return False
        
# for i in range(min(bloomDay),max(bloomDay)+1):
#     if possible(bloomDay,i,m,k):
#         print(i)
#         break


bloomDay = [1, 10, 3, 10, 2]
m = 3
k = 1

def possible(arr, day, k):
    no_of_bouqets = 0
    count = 0

    for i in arr:
        if i <= day:
            count += 1
        else:
            no_of_bouqets += count // k
            count = 0

    no_of_bouqets += count // k

    return no_of_bouqets


low, high = min(bloomDay), max(bloomDay)

if m*k > len(bloomDay):
    print("Error Question edge case")

while low <= high:
    mid = low + (high - low) // 2

    if possible(bloomDay, mid, k) >= m:
        high = mid - 1
    else:
        low = mid + 1

print(low)