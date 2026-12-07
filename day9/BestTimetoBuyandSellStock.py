prices = [7,1,5,3,6,4]
max_p = 0
least = prices[0]
for i in range(len(prices)) :
    if prices[i] < least :
        least = prices[i]
    elif prices[i] - least > max_p :
        max_p = prices[i] - least
print(max_p) 