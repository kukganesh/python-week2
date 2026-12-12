prices = [7,1,5,3,6,4]
lowest = prices[0]
maxP = 0
for n in prices :
    if n < lowest :
        lowest = n
    elif n - lowest >= maxP :
        maxP = n - lowest
print(maxP)