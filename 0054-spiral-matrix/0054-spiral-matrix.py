class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        m=len(matrix)
        n=len(matrix[0])
        vis=[[False]* n for _ in range(m)]
        l=[matrix[0][0]]
        vis[0][0] =True
        i,j=0,0
        x=0
        while len(l) < m*n:
            while j < n-1 and not vis[i][j+1]:
                
                l.append(matrix[i][j+1])
                vis[i][j+1] = True
                j+=1
            while i < m-1 and not vis[i+1][j]:
                l.append(matrix[i+1][j])
                vis[i+1][j] = True
                i+=1
            while j > 0 and not vis[i][j-1]:
                l.append(matrix[i][j-1])
                vis[i][j-1] = True
                j-=1
            while i > 0 and not vis[i-1][j]:
                l.append(matrix[i-1][j])
                vis[i-1][j] = True
                i-=1
            x+=1
        return l
            