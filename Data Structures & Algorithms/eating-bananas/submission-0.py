class Solution:
    def hoursTaken(self, piles: List[int], k: int):
        totalHours = 0 
        for pile in piles:
            totalHours += ((pile + (k - 1)) // k)
        return totalHours
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        maxBananas = max(piles)
        i = 1
        while i < maxBananas:
            mid = (i + maxBananas) // 2
            if self.hoursTaken(piles, mid) > h:
                i = mid + 1
            else:
                maxBananas = mid 
        return i
        

        