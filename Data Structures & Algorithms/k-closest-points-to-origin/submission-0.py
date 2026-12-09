class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        def l2(point):
            return math.sqrt(point[0]**2 + point[1]**2)
        dists = {ind: l2(point) for ind, point in enumerate(points)}
        sorted_keys = sorted(dists.items(), key=lambda item: item[1])

        return [points[sorted_keys[i][0]] for i in range(k)]