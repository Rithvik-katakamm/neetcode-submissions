class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        seen = {}

        for idx in range(len(nums)):
            compli = target - nums[idx]

            if compli in seen:
                return [seen[compli], idx]

            seen[nums[idx]] = idx






                 