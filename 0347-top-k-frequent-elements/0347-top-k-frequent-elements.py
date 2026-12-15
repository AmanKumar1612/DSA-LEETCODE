import heapq
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        d={}
        for i in nums:
            if i in d:
                d[i]+=1
            else:
                d[i]=1
        
        x=[]
        for i in d:
            heapq.heappush(x,(-d[i],i))
        
        ans=[]
        for i in range(k):
            ans.append(heapq.heappop(x)[1])
        return ans