class Solution:
    from collections import Counter
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        hi = Counter(nums)
        answer = [item for item, value in hi.most_common(k)]
        return answer 

        