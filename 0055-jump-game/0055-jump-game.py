from functools import cache
class Solution:
    def canJump(self, nums: list[int]) -> bool:
        n=len(nums)
        @cache
        def fun(i):
            
            if i >= n-1 :
                return True
            if  nums[i] == 0:
                return False
            for j in range(nums[i]):
                x=fun(i+j+1)
                if x:
                    return True
            return False
        return fun(0)