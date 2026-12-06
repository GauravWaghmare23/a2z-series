nums1 = [1, 2, 3, 0, 0, 0]
m = 3
nums2 = [2, 5, 6]
n = 3

index = (m+n) - 1
i = m - 1
j = n - 1

while i >= 0 and j >= 0:
    if nums1[i] > nums2[j]:
        nums1[index] = nums1[i]
        i -= 1
        index -= 1
    else:
        nums1[index] = nums2[j]
        j -= 1
        index -= 1
        
while i >= m:
    nums1[index] = nums1[i]
    i -= 1
    index -= 1
    
while j >= n:
    nums1[index] = nums2[j]
    j -= 1
    index -= 1
    
print(nums1)