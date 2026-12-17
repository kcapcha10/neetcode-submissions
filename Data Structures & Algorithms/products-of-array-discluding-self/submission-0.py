class Solution:
    import math
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        answer = []
        curFix = 1
        for num in nums:
            answer.append(curFix)
            curFix *= num
        i = len(nums) - 1
        curFix = 1
        while i >= 0:
            answer[i] *= curFix
            curFix *= nums[i]
            i -= 1
        return answer
        


        


        