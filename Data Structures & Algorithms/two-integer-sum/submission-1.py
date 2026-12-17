class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hello = {}
        for s in range(len(nums)):
            if target - nums[s] in hello:
                return [hello[target - nums[s]], s]
            hello[nums[s]] = s
        return 1


        