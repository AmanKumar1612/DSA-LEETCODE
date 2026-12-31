class Solution:
    def countAndSay(self, n: int) -> str:
        dp={1:'1'}
        def count(s):
            c=0
            ans=''
            x=s[0]
            for i in s:
                if x == i:
                    c+=1
                else:
                    ans+=str(c)+x
                    x=i
                    c=1
            ans+=str(c)+x
            return ans
        def fun(n):
            
            if n in dp:
                return dp[n]
            dp[n] = count(fun(n-1))[:]
            return dp[n]
        return fun(n)
