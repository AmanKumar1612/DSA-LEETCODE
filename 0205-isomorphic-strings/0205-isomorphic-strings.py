class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        l=len(s)
        if l != len(t):
            return False
        d={}
        arr=[]
        for i in range(l):
            if s[i] in d:
                if d[s[i]] != t[i]:
                    return False
            else:
                if t[i] in arr:
                    return False
                d[s[i]] = t[i]
                arr.append(t[i])
        return True