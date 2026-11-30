class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        checkDup = {}
        for num in nums:
            if num not in checkDup:
                checkDup[num] = 1
            else:
                return True
        return False