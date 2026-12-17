class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        globalMax = 0
        l = 0
        hi = set()
        for r in range(len(s)):
            while s[r] in hi:
                hi.remove(s[l])
                l += 1
            hi.add(s[r])
            globalMax = max(globalMax, r - l + 1)
        return globalMax 






        