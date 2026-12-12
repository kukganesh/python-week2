nums = [-2,1,-3,4,-1,2,1,-5,4]
maxS = nums[0]
current = 0
for i in nums :
    fresh = i
    current = max(fresh, fresh+current)
    maxS = max(maxS,current)

print(maxS)
