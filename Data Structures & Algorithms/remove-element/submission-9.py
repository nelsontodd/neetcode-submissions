class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        nums = sorted(nums)
        k = 0
        for i in range(len(nums)):
            if nums[i] == val:
                #swap
                if i >= len(nums) - k:
                    continue
                tmp = nums[-1-k]
                nums[-1-k] = nums[i]
                nums[i] = tmp
                k+=1
        print(f"{k}: {nums}")
        nums = sorted(nums, reverse=True)
        return k+1