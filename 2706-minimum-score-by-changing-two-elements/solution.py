class Solution(object):
    def minimizeSum(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        nums.sort()
        print(nums)
        # should be greedy, we can always make the min abs diff 0
        
        N = len(nums)
        if N <= 3:
            return 0
        return min(nums[-2] - nums[1], nums[-1] - nums[2], nums[-3] - nums[0])
        
