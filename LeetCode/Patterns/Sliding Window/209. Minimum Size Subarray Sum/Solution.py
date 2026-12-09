class Solution:
    def minSubArrayLen(self, target: int, nums: list[int]) -> int:
        count = 0
        left = 0
        s = 0
        min_len = float('inf')
        for right in range(len(nums)):
            s += nums[right]
            
            while s >= target:
                length = right-left+1
                min_len  = min(length,min_len)
                s -= nums[left] 
                left += 1
                count += 1

            
        if min_len == float('inf'):
            return 0
            
        return min_len
     