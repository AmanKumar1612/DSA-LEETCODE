class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        d={}
        for i in nums:
            if i in d:
                return True
            d[i] = 0
        return False