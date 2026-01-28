class Solution(object):
    def twoSum(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: List[int]
        """
        m = dict()
        for index, value in enumerate(nums):
            if target - value in m:
                return [index, m.get(target - value)]
            else:
                m[value] = index
