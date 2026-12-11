nums = [0,0,0]
k = 2
maxL = 0
left = 0
count = 0
for right in range(len(nums)):
    if nums[right] == 0 :
        count += 1
    while count > k :
        if nums[left] == 0 :
            count -= 1
        left += 1
    maxL = max(maxL, right -  left + 1)
print(maxL)