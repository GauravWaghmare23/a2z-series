nums1 = [3, 4, 6, 7, 9, 9]
nums2 = [1, 5, 7, 8, 8]

i,j = 0,0
union = []

def addUniqueUnion(num):
    if not union or union[-1] != num:
        union.append(num)

while i < len(nums1) and j < len(nums2):
    
    if nums1[i] == nums2[j]:
        addUniqueUnion(nums1[i])
        i += 1
        j += 1
    elif nums1[i] < nums2[j]:
        addUniqueUnion(nums1[i])
        i += 1
    else:
        addUniqueUnion(nums2[j])
        j += 1

while i < len(nums1):
    addUniqueUnion(nums1[i])
    i += 1
    
while j < len(nums2):
    addUniqueUnion(nums2[j])
    j += 1
    
print(union)