class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        for i in range((n//2)+1):
            x=2**i
            print(x)
            if x == n:
                return True
            if x > n:
                return False
        return False