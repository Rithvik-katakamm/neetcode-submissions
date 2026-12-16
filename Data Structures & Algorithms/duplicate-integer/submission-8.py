class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = {}

        for i in nums:
            if nums in seen:
                return True
            seen[i] = 0

        return True