import sys
nums = [-1,-1,0,1,1,0]
total = sum(nums)

Lsum = 0
for i in range(len(nums)) :
    Rsum = total - Lsum - nums[i]
    if Lsum == Rsum :
        print(i)
        sys.exit()
    Lsum += nums[i]
print(-1)