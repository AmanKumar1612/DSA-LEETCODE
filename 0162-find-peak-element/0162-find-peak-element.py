class Solution:
    def findPeakElement(self, nums: list[int]) -> int:
        l=len(nums)
        if l < 3:
            return nums.index(max(nums))
        for i in range(1,l-1):
            if nums[i-1] < nums[i] and nums[i+1] < nums[i]:
                return i
        return nums.index(max(nums))