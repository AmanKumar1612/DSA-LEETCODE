class Solution:
    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        ans=[]
        l=len(candidates)
        def find(arr,n,s):
            if s == target:
                ans.append(arr[::])
                return
            if s > target or n == l :
                return
            x=candidates[n]
            arr.append(x)
            find(arr,n,s+x)
            arr.pop()
            find(arr,n+1,s)
        find([],0,0)
        return ans