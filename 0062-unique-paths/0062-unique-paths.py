class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp={}
        def find(i,j):
            if (i,j) in dp:
                return dp[(i,j)]
            if i == m-1 and j == n-1:
                return 1
            if i < 0 or i > m-1 or j < 0 or j > n-1:
                return 0
            right=find(i,j+1)
            down=find(i+1,j)
            dp[(i,j)] = right + down
            return dp[(i,j)]
        return find(0,0)