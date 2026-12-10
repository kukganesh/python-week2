class NumArray():

    def __init__ (self, nums) :
        self.nums = nums
        sums = []
        sumi = 0
        for i in nums :
            sumi += i
            sums.append(sumi)
            print(sums)
        self.sums = sums

    def sumRange(self, left, right) :
        return self.sums[right] - self.sums[left] + self.nums[left]

N = NumArray([-2, 0, 3, -5, 2, -1])
print(N.sumRange(0, 2))
print(N.sumRange(2, 5))
print(N.sumRange(0, 5))