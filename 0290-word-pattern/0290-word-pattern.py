class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        l=len(pattern)
        st=s.split()
        if l != len(st):
            return False
        d={}
        arr=[]
        for i in range(l):
            if pattern[i] in d :
                print(pattern[i],st[i])
                if d[pattern[i]] != st[i]:
                    return False
            else:
                if st[i] in arr:
                    return False
                d[pattern[i]] = st[i]
                arr.append(st[i])
        return True