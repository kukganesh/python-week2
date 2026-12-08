import sys
'''
# problem 844
def backSpace(p):
    stack = []
    for i in p :
        if stack and i == "#" :
            stack.pop()
            print (stack)
        elif i != "#" :
            stack.append(i)
            print(stack)
    return stack

s = "y#fo##f"
t = "y#f#o##f"    
#s1 = backSpace(s)
s2 = backSpace(t)
if s1 == s2 :
    print("True")
else :
    print("False")
# problem 724
nums = [1,2,3]
total = sum(nums)
left = 0
for i in range(len(nums)) :
    left = sum(nums[:i])
    right = total - left - nums[i]
    if right == left :
        print(i)
        sys.exit(i)
print(-1)
'''
#problem 303
nums = [-2, 0, 3, -5, 2, -1]
rsum = 0
Esum = []
for i in range(len(nums)) :
    rsum += nums[i]
    Esum.append(rsum)
    print(Esum)

        

def sumRange(self, left, right):
    ssum = self[right] - self[left]

sumRange(Esum, 0, 2)