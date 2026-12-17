from itertools import islice
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        min_heap = [x for x in islice(nums, k)]
        heapq.heapify(min_heap)
        for num in nums[k:]:
            heapq.heappushpop(min_heap, num)
        return min_heap[0]

        