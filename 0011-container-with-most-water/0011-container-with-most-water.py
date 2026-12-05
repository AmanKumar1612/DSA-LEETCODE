class Solution:
    def maxArea(self, height: list[int]) -> int:
        max_a=0
        l=0
        r=len(height) - 1
        while l < r:
            a=min(height[l],height[r]) * (r-l)
            max_a=max(a,max_a)
            if height[l] < height[r] :
                l+=1
            else:
                r-=1
        return max_a