class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        # defining hshy to store seen numbers 
        seen = {}

        for idx in range(len(nums)):
            compli = target - nums[idx]

            if compli in seen:
                return [seen[complidx], idx]

            seen[nums[idx]] = idx







                 