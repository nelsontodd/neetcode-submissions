# Definition for a pair.
# class Pair:
#     def __init__(self, key: int, value: str):
#         self.key = key
#         self.value = value
class Solution:
    def insertionSort(self, pairs: List[Pair]) -> List[List[Pair]]:
        if len(pairs) == 0:
            return []
        pairslists = [[*pairs]]
        for i, pair in enumerate(pairs):
            
            if i == 0:
                continue
            j = i - 1
            while j >= 0 and pairs[j].key > pairs[j+1].key:
                tmp = pairs[j]
                pairs[j] = pairs[j+1]
                pairs[j+1] = tmp
                j-=1
            pairslists.append([*pairs])
        return pairslists