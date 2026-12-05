class Solution:
    def missingNumber(self, nums: list[int]) -> int:
        l=len(nums)
        for i in range(l):
            if i+1 not in nums:
                return i+1
        return 0 