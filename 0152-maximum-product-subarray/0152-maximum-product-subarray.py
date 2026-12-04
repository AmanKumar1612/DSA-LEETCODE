class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        cur_max = cur_min = res = nums[0]
        
        for num in nums[1:]:
            candidates = (num, cur_max * num, cur_min * num)
            cur_max = max(candidates)
            cur_min = min(candidates)
            res = max(res, cur_max)
            
        return res