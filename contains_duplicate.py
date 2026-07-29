'''
Given an integer array nums, return true if any value appears more than once in the array, otherwise return false.
'''


class Solution:
    def containsDuplicate(self, nums: List[int] -> bool):
        set_a = set()
        for i in nums:
            if i in set_a:
                return True
            else:
                set_a.add(i)
        return False


