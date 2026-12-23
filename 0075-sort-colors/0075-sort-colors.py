class Solution:
    def sortColors(self, nums: list[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        a=0
        b=0
        c=0
        while nums:
            x=nums.pop()
            if x == 0:
                a+=1
            elif x == 1:
                b+=1
            else:
                c+=1
        for i in range(a):
            nums.append(0)
        for i in range(b):
            nums.append(1)
        for i in range(c):
            nums.append(2)