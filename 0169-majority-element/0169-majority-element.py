class Solution:
    def majorityElement(self, nums: list[int]) -> int:
        l=len(nums)
        d={}
        m=[0,0]
        for i in nums:
            if i in d:
                d[i]+=1
                if d[i] > m[0]:
                    m[0] = d[i]
                    m[1]=i
            else:
                d[i]=1
            if d[i] > l//2:
                return i
        return m[1]