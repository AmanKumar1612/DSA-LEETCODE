class Solution:
    def subsetsWithDup(self, nums: list[int]) -> list[list[int]]:
        nums.sort()
        ans=[]
        l=len(nums)
        def find(arr,n):
            if arr not in ans:
                ans.append(arr[::])
            if n == l :
                return
            x=nums[n]
            arr.append(x)
            find(arr,n+1)
            arr.pop()
            find(arr,n+1)
        find([],0)
        return ans