class Solution:
    def search(self, nums: List[int], target: int) -> int:
        low = 0
        high = len(nums) - 1
        while low < high:
            mid = (low + high) // 2
            if nums[mid] >= target:
                high = mid 
            else :
                low = mid + 1
        if nums[low] != target:
            low = -1
        return low
        