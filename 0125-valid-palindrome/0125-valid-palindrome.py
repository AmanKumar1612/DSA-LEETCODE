class Solution:
    def isPalindrome(self, s: str) -> bool:
        st=''
        rst=''
        for i in s:
            if not i.isalnum():
                continue
            i=i.lower()
            st+=i
            rst=i+rst
        return st == rst