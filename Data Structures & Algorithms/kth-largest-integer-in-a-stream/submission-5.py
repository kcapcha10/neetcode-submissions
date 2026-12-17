class KthLargest:
    import heapq
    from itertools import islice
    def __init__(self, k: int, nums: List[int]):
        self.k = k
        min_heap = [x for x in islice(nums, k)]
        heapq.heapify(min_heap)
        self.min_heap = min_heap
        for num in nums[k:]:
            heapq.heappushpop(min_heap, num)
        if min_heap: 
            self.curKthLargest = min_heap[0]
    def add(self, val: int) -> int:
        if len(self.min_heap) < self.k:
            heapq.heappush(self.min_heap, val)
        else:
            heapq.heappushpop(self.min_heap, val)
        self.curKthLargest = self.min_heap[0]
        return self.curKthLargest
        
