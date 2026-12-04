class Solution:
    def findMin(self, nums: list[int]) -> int:
        start=0
        end=len(nums) - 1
        m=nums[0]
        while start < end:
            mid=(start+end) // 2
            m=min(m,nums[mid],nums[start],nums[end])
            if nums[start] > nums[end] and nums[mid] > nums[start] :
                start=mid
            else:
                end=mid
        return m