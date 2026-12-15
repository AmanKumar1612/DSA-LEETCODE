import heapq
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        x=[]
        for i in nums:
            heapq.heappush(x,-i)
        for i in range(k-1):
            heapq.heappop(x)
        return -heapq.heappop(x)