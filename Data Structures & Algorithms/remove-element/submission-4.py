class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        k = 0
        new = []
        for num in nums:
            if num != val:
                k+=1
                new.append(num)
        print(new)
        return new