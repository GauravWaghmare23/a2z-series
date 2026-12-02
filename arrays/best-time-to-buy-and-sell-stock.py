prices = [7, 1, 5, 3, 6, 4]

### brute force approach

# min_index = 0

# for i in range(len(prices)):
#     if prices[i] < prices[min_index]:
#         min_index = i

# max_profit = 0
# max_profit_index = min_index

# for i in range(min_index + 1, len(prices)):
#     if prices[i] - prices[min_index] > max_profit:
#         max_profit = prices[i] - prices[min_index]
#         max_profit_index = i

# print("Buy price:", prices[min_index])
# print("Sell price:", prices[max_profit_index])
# print("Maximum profit:", max_profit)

### optimal approach

min_price = prices[0]
max_profit = 0

for i in range(len(prices)):
    if min_price > prices[i]:
        min_price = prices[i]
        
    profit = prices[i] - min_price
    max_profit = max(max_profit,profit)
    
print(f"Output : {max_profit}")