def productExceptSelf(nums):
        product = 1
        k = len(nums) - 1 
        left = [1]
        right = [1]
        ans = []
        for i in range(1, len(nums))  :
            left.append(left[i-1] * nums[i-1])
        print(left)
        for i in range(1,len(nums)) :
            print("right",nums[i-k], right[i-1])
            right.append(right[i-1]*nums[k - i + 1])
        print(right)
        for i in range(len(nums)) :
            print(right[k - i], left[i])
            ans.append(left[i] * right[k - i])
        return ans

nums = [1,2,3,4]
print(productExceptSelf(nums))