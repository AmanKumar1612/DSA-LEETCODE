class Solution:
    def isPalindrome(self, s: str) -> bool:
        st=''
        rst=''
        for i in s:
            if i not in 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890':
                continue
            i=i.lower()
            st+=i
            rst=i+rst
        return st == rst