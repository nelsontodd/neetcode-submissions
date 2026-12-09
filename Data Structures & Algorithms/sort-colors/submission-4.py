class Solution:
    def sortColors(self, nums: List[int]) -> None:
        """
        Do not return anything, modify nums in-place instead.
        """
        def swap(i,j):
            temp = nums[j]
            nums[j] = nums[i]
            nums[i] = temp

        swapind = 0
        for ind, num in enumerate(nums):
            if num == 0:
                swap(ind, swapind)
                swapind +=1
                print(f"swapind is now {swapind}, nums: {nums}")

        for ind, num in enumerate(nums):
            if ind < swapind:
                continue
            print(f"(2) Ind {ind} out of {len(nums)}, num: {num}")
            if num == 1:
                swap(ind, swapind)
                print(f"(2) swapind is now {swapind}, nums: {nums}")
                swapind +=1
        
        