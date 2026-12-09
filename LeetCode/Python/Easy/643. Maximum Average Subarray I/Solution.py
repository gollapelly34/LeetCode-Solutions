class Solution:
    def findMaxAverage(self, nums: list[int], k: int) -> float:
        s = sum(nums[:k])
        max_sum = s
        for i in range(k,len(nums)):
            s += nums[i]
            s-= nums[i-k]
            max_sum = max(s,max_sum)
        return max_sum/k
            



        """
        s = 0
        n = len(nums)
        for i in range(k):
            s += nums[i]

        maxi = s
        for i in range(k,n):
            s = s + nums[i] - nums[i-k]
            maxi = max(maxi,s)
        return maxi/k
        
        """
            
