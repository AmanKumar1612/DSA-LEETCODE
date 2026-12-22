class Solution:
    def jump(self, nums: list[int]) -> int:
        l=len(nums)
        dp=[float('inf')] * l
        dp[-1] = 0
        print(dp)
        for i in range(l-1,-1,-1):
            for j in range(nums[i],0,-1):
                if i+j < l:
                    dp[i] = min(dp[i],dp[j+i]+1)
        return dp[0]