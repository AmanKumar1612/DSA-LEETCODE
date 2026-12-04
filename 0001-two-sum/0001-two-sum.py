class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        l=len(nums)
        for i in range(l):
            for j in range(l):
                if i == j:
                    continue
                if nums[i] + nums[j]  == target:
                    return [i,j]
            