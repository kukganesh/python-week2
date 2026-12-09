'''# problem 209
import sys
target = 11
nums = [1,1,1,1,1,1,1,1,1,1,1,1,1,2,1]

left = 0
k = len(nums)
sum_Sarr = 0
min_size = k
current_len = 0
if sum(nums) < target :
    sys.exit("0") 
for right in range(left,k) :
    sum_Sarr += nums[right]
    while sum_Sarr >= target :
        min_size = min(min_size, right-left+1)
        sum_Sarr -= nums[left]
        left += 1
print(min_size)

#problem 392
def isSubsequence( s, t):
        tracker = 0
        if len(s.strip()) == 0 :
            return True
        for i in range(len(t)):
            print(t[i], s[tracker])
            if t[i] == s[tracker] :
                tracker += 1
                print("matched")
        if tracker == len(s) :
            return True
        return False

s = "abc"
t = "ahbgdc"
if isSubsequence( s, t) :
    print("yes")
else:
     print("No")
'''
# problem 1004
nums = [1,1,1,0,0,0,1,1,1,1,0]
k = 2
left = 0
zeroes = 0
best = 0
for right in range(len(nums)) :
    if nums[right] == 0 :
        zeroes += 1
    while zeroes > k :
        if nums[left] == 0 :
            zeroes -= 1
        left += 1
    if best <  right - left + 1 :
        best =  right - left + 1
print(best)