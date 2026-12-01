nums = [1,2,3,4,5,6,7]
k = 3

k = k % len(nums)

def reverse(start,end,arr):
    while start < end:
        temp = arr[start]
        arr[start] = arr[end]
        arr[end] = temp
        start += 1
        end -= 1
        
reverse(0,len(nums)-1,nums)
reverse(0,k-1,nums)
reverse(k,len(nums)-1,nums)

print(nums)