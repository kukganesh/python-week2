def twoSum(nums, target) :

    seen = {}
    for i in range(len(nums)) :
        complementory = target - nums[i]
        if complementory in seen :
            return [seen[complementory],i]
        
        seen[nums[i]] = i


n = [2,7,11,15]
t = 9

print(twoSum(n,t))