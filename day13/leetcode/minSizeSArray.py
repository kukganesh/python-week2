from sys import exit
target = 7
nums = [4,3,7]
current_sum = 0
minSize = len(nums) + 1
left = 0
if sum(nums) < target :
    exit("0")
for right in range(len(nums)) :
    current_sum += nums[right] 
    while current_sum >= target :
        minSize = min(minSize, right - left + 1)
        print(current_sum)
        current_sum -= nums[left]
        left += 1
    print(right, left, minSize, current_sum, sep="::")
print(minSize)