# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def swap(self, pairs, k, l):
        tmp = pairs[k]
        pairs[k] = pairs[l]
        pairs[l] = tmp
        return pairs
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        if len(pairs) == 0:
            return []
        out = [pairs.copy()]
        for i in range(1,len(pairs)):
            j = i-1
            out.append(pairs.copy())
            while j >= 0 and pairs[j].key > pairs[j+1].key:
                pairs = self.swap(pairs, j+1, j)
                j-=1
        return out
        