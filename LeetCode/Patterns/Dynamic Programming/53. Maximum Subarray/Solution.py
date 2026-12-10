class Solution:
    def maxSubArray(self, nums: List[int]) -> int:
        cur_sum = 0
        maxi = float("-inf")
        for i in range(len(nums)):
            cur_sum = max(cur_sum + nums[i],nums[i])
            maxi = max(cur_sum,maxi)
        return maxi


        """
        maxi = nums[0] # kandonms algorihtm
        n = len(nums)
        s=0
        for i in range(n) :
            if(s<0):
                s=0
            s += nums[i]
            maxi = max(maxi,s)
        return maxi
        """

