class Solution:
    def exist(self, board: list[list[str]], word: str) -> bool:
        m=len(board)
        n=len(board[0])
        vis=[[False] * n for _ in range(m)]
        def fun(i,j,k):
            if board[i][j] != word[k]:
                return False
            if k == len(word)-1:
                return True
            vis[i][j] = True
            if i < m-1 and not vis[i+1][j] and fun(i+1,j,k+1):
                return True
            if j < n-1 and not vis[i][j+1] and fun(i,j+1,k+1):
                return True
            if i > 0 and not vis[i-1][j] and fun(i-1,j,k+1):
                return True
            if j > 0 and not vis[i][j-1] and fun(i,j-1,k+1):
                return True
            vis[i][j] = False
            return False


        x=word[0]
        for i in range(m):
            for j in range(n):
                if board[i][j] == x:
                    
                    if fun(i,j,0):
                        return True
        return False