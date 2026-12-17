class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        from collections import Counter
        answer = Counter(nums)
        return len(answer) != len(nums)
        