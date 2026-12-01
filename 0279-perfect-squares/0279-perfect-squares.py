class Solution:
    def numSquares(self, n: int) -> int:
        x=int(n**0.5)
        arr=[i*i for i in range(1,x+1)]
        
        dp=[n+1]*(n+1) 
        dp[0]=0
        for i in range(1,n+1):
            for j in arr:
                if i-j >=0:
                    dp[i]=min(dp[i],1+dp[i-j])
        return dp[-1] if dp[-1] !=n+1 else -1