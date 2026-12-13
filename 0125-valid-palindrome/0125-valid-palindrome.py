class Solution:
    def isPalindrome(self, s: str) -> bool:
        st=''
        for i in s:
            if i not in 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890':
                continue
            i=i.lower()
            st+=i
        return st == st[::-1]