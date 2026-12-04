class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        prod=1
        c=0
        for i in nums:
            if i == 0:
                c+=1
                continue
            prod*=i
        if c>1:
            return [0] * len(nums)
        arr=[]
        if c == 1:
            for i in nums:
                if i == 0:
                    arr.append(prod)
                else:
                    arr.append(0)
        else:
            for i in nums:
                arr.append(prod//i)
        return arr
