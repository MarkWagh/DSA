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


'''
Solution: iterate over the list, check if each element exists in the empty set created. If it doesn't exist, add the value to the set
If it exists already in the set, you incurred a duplicate just return True (nums contains duplicate) otherwise return False once outside the for loop.
The time complexity of this code is O(n) and the "in" look up for sets is O(1) that is why we are using sets.
Remember, we can use the in membership on the list as well, but the in membership on lists does a linear search, but sets and dict use hashMaps reducing the look-up time
'''