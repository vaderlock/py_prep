class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
    
        vals = set()
        for i in nums:
            if i in vals:
                return True
            vals.add(i)
        return False