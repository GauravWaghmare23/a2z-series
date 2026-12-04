nums = [0, 3, 7, 2, 5, 8, 4, 6, 0, 1]

## better solution

# last_smaller = float("-inf")
# curr_count = 0
# longest_sequence = 0

# nums.sort()

# for i in range(len(nums)):
#     if nums[i] == last_smaller:
#         continue
#     if nums[i]-1 == last_smaller:
#         curr_count += 1
#         last_smaller = nums[i]
#     elif nums[i]-1 != last_smaller:
#         last_smaller = nums[i]
#         curr_count = 1
#     longest_sequence = max(longest_sequence,curr_count)
    
# print(longest_sequence)

## optimal solution

curr_num = float("-inf")
longest = 0
curr_count = 0

hashset = set(nums)

for i in range(len(nums)):
    if nums[i] - 1 not in hashset:
        curr_num = nums[i]
        curr_count = 1
        
        while curr_num + 1 in hashset:
            curr_num += 1
            curr_count += 1
            
        longest = max(longest,curr_count)
        
print(longest)

        