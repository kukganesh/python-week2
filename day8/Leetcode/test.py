def findMaxAverage(nums, k):
        window_avg = (lambda x, k: sum(x[:k]))/k
        max = 0
        for i in range(0,len(nums) - k + 1) :
            window_avg = (lambda x, k: sum(x[i:k+i]))/k
            if window_avg > max :
                max = window_avg
        return window_avg  

nums = [1,12,-5,-6,50,3]
k = 4
print(findMaxAverage(nums,k))