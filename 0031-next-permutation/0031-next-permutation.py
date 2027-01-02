class Solution:
    def nextPermutation(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        pivot=None
        l=len(nums)
        for i in range(l-1,0,-1):
            if nums[i] > nums[i-1]:
                pivot=i-1
                break
        if pivot is None:
            nums.reverse()
            return
        j = l - 1
        while nums[j] <= nums[pivot]:
            j -= 1
        nums[pivot], nums[j] = nums[j], nums[pivot]
        left, right = pivot + 1, l - 1
        while left < right:
            nums[left], nums[right] = nums[right], nums[left]
            left += 1
            right -= 1
        return nums