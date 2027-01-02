import heapq
class Solution:
    def secondHighest(self, s: str) -> int:
        x=[]
        d={'0':0,'1':1,'2':2,'3':3,'4':4,'5':5,'6':6,'7':7,'8':8,'9':9}
        d1=[]
        for i in s:
            if i  in d and i not in d1 :
                d1.append(i)
                heapq.heappush(x,-d[i])
        if len(x) == 0:
            return -1
        heapq.heappop(x)
        if len(x) == 0:
            return -1
        return -heapq.heappop(x)