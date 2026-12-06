def findMaxAverage(nums, k):
        window_sum = sum(nums[:k])
        max = window_sum
        for i in range(k,len(nums)) :
            window_sum += nums[i] - nums[i-k]
            if window_sum > max :
                max = window_sum
        return max / k 

nums = [1,12,-5,-6,50,3]
k = 4
print(findMaxAverage(nums,k))