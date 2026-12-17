import heapq
import math
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        max_heap = [(math.sqrt(math.pow(point[0], 2) + math.pow(point[1], 2)), i)  for i, point in enumerate(points[:k])]
        heapq.heapify_max(max_heap)
        for i, point in enumerate(points[k:]):
            heapq.heappushpop_max(max_heap, (math.sqrt(math.pow(point[0],2) + math.pow(point[1], 2)), i + k))
        answer = [points[i[1]] for distance, i in enumerate(max_heap)]
        return answer


        