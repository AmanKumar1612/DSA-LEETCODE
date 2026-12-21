class Solution:
    def merge(self, nums1: list[int], m: int, nums2: list[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        for i in range(n):
            nums1.pop()
        i,j=0,0
        while i < len(nums1) and j < n:
            print(nums1,nums2,i,j)
            if nums1[i] >= nums2[j]:
                nums1.insert(i,nums2[j])
                j+=1
                i+=1
            else:
                i+=1
        
        while j < n:
            nums1.append(nums2[j])
            j+=1
