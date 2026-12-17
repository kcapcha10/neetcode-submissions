import heapq
class MedianFinder:
    def __init__(self):
        self.small = []
        self.large = []
    def addNum(self, num: int) -> None:
        hi = heapq.heappushpop_max(self.small, num)
        heapq.heappush(self.large, hi)
        if len(self.large) > len(self.small):
            heapq.heappush_max(self.small, heapq.heappop(self.large))
    def findMedian(self) -> float:
        if len(self.large) == len(self.small):
            return (self.large[0] + self.small[0]) / 2
        return self.small[0]


        
        