class Solution:
    def maxSubarraySumCircular(self, nums: list[int]) -> int:
        maxi = nums[0]
        mini = nums[0]
        curr_sum = 0
        curr_min = 0
        total = sum(nums)
        
        for i in range(len(nums)):
            curr_sum = max(curr_sum + nums[i], nums[i])
            maxi = max(maxi, curr_sum)

            curr_min = min(curr_min + nums[i], nums[i])
            mini = min(mini, curr_min)

        if maxi < 0:
            return maxi

        return max(maxi, total - mini)
