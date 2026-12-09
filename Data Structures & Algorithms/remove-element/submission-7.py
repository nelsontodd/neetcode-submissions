class Solution:
    def removeElement(self, nums: List[int], val: int) -> int:
        _new = []
        for num in nums:
            if num != val:
                _new.append(num)
        return _new