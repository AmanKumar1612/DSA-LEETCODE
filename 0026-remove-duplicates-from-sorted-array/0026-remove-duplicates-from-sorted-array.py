class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        
        ans=[]
        for i in nums:
            if i not in ans:
                ans.append(i)
        nums[:] = ans
        
        return len(ans)