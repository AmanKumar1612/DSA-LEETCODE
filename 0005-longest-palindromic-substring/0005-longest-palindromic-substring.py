class Solution:
    def longestPalindrome(self, s: str) -> str:
        def check(a):
            return a==a[::-1]
        c=0
        a=0
        l=len(s)
        ans=''
        while a < l:
            b=a
            while b < l:
                x=s[a:b+1]
                if check(x):
                    if len(x) > c:
                        c=len(x)
                        ans=x
                b+=1
            a+=1
        return ans