class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        gn = []
        greatest = -1
        for i in arr[::-1]:
            gn.append(greatest)
            if i > greatest:
                greatest = i
        return gn[::-1]
