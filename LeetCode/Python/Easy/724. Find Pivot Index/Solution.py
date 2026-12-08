class Solution:
    def pivotIndex(self, nums: list[int]) -> int:


        
        left = 0
        right = len(nums)-1
        l_s = 0
        r_s = sum(nums)
        while(left<=right):
            r_s -= nums[left]
            if(r_s == l_s):
                return left
            l_s += nums[left]
            left += 1
        return -1
        
        


        