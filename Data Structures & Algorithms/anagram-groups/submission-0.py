class Solution:
    from collections import defaultdict
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hi = defaultdict(list)
        for s in strs:
            hi[tuple(sorted(s))].append(s)
        return list(hi.values())

        