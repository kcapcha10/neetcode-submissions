class Solution:
    def encode(self, strs: List[str]) -> str:
        hi = ""
        for s in strs:
            hi += str(len(s))
            hi += "#"
            hi += s
        return hi 
    def decode(self, s: str) -> List[str]:
        answer = []
        i = 0
        while i < len(s):
            j = s.index("#", i)
            n = int(s[i:j])
            answer.append(s[j + 1: j + 1 + n])
            i = j + 1 + n
        return answer
            
