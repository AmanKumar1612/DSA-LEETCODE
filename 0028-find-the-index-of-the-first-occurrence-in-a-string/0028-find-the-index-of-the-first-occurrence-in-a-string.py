class Solution:
    def strStr(self, haystack: str, needle: str) -> int:
        if haystack == needle:
            return 0
        l=len(needle)
        for i in range(len(haystack) - l+1):
            word=haystack[i:l+i]
            if word == needle:
                return i
        return -1