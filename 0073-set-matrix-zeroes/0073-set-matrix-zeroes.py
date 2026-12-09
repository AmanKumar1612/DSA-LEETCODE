class Solution:
    def setZeroes(self, matrix: list[list[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        m=len(matrix)
        n=len(matrix[0])
        def change(i,j):
            x=i+1
            while x < m:
                matrix[x][j] =0
                x+=1
            x=i-1
            while x >=0:
                matrix[x][j] =0
                x-=1
            x=j+1
            while x < n:
                matrix[i][x] =0
                x+=1
            x=j-1
            while x >= 0:
                matrix[i][x] =0
                x-=1
        l=[]
        for i in range(m):
            for j in range(n):
                if matrix[i][j] == 0:
                    l.append([i,j])
        while l:
            i,j = l.pop()
            change(i,j)