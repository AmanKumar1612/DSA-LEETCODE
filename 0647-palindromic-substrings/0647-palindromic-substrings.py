class Solution:
    def countSubstrings(self, s: str) -> int:
        def check(a):
            return a==a[::-1]
        c=0
        a=0
        l=len(s)
        while a < l:
            b=a
            while b < l:
                if check(s[a:b+1]):
                    c+=1
                b+=1
            a+=1
        return c