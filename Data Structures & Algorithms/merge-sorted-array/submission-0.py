class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        for ind, i in enumerate(nums2):
            j = len(nums1)-len(nums2)-1+ind
            nums1[j+1] = i
            while j >= 0 and nums1[j] > i:
                tmp = nums1[j]
                nums1[j] = nums1[j+1]
                nums1[j+1] = tmp
                j-=1
        return nums1