class Solution:
    def findMaxConsecutiveOnes(self, nums: List[int]) -> int:
        max_ones = 0

        candidate = 0
        for i in nums:
            if i == 1:
                candidate +=1
                if candidate > max_ones:
                    max_ones = candidate
            else:
                candidate = 0
                
        return max_ones