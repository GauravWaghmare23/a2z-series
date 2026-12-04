nums = [-2, 1, -3, 4, -1, 2, 1, -5, 4]


## brute force approach


# max_sum = float('-inf')

# for i in range(len(nums)):

#     for j in range(i, len(nums)):
        
#         current_sum = 0
        
#         for k in range(i,j+1):
#             current_sum += nums[k]
            
#         max_sum = max(current_sum, max_sum)
        

# print(max_sum)

## optimal approach

curr_sum = 0
max_sum = 0

for i in range(len(nums)):
    curr_sum += nums[i]
    max_sum = max(curr_sum,max_sum)
    if curr_sum < 0:
        curr_sum = 0

print(max_sum)






