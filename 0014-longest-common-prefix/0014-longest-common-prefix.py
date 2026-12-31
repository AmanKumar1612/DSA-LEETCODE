class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        x=strs[0]
        if x == '':
            return ''
        a=''
        ans=''
        for i in x:
            a+=i
            for j in strs:
                if  not j.startswith(a):
                    return ans
            ans=a[:]
        return ans
