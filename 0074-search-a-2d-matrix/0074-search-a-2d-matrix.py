class Solution:
    def searchMatrix(self, matrix: list[list[int]], target: int) -> bool:
        m=len(matrix)
        n=len(matrix[0])
        if m == 1 and n == 1:
            if matrix[0][0] == target:
                return True
        if m == 1:
            u = 0
        else:
            u=0
            d=m-1
            while u < d:
                
                mid=(u+d) // 2
                if matrix[mid][0] <= target <= matrix[mid][-1]:
                    u = mid
                    break
                elif target < matrix[mid][0]:
                    d=mid - 1
                else:
                    u=mid + 1
        
        l=0
        r=n - 1
        while l <= r:
            m=(l+r) // 2
            if matrix[u][m] == target:
                return True
            elif matrix[u][m] > target:
                r = m - 1
            else:
                l = m + 1
        return False