class Solution:
    def replaceElements(self, arr: List[int]) -> List[int]:
        arrg = [-1] * len(arr)
        for i in range(len(arr)-1):
            right = sorted(arr[i+1:])
            arrg[i] = right[-1]
        return arrg