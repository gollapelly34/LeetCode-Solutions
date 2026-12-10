class Solution:
    def rotate(self, nums: list[int], k: int) -> None:
        k = k % len(nums)
        nums = self.reverse(nums,0,len(nums)-1)
        nums = self.reverse(nums,k,len(nums)-1)
        nums = self.reverse(nums,0,k-1)       
    
    def reverse(self,nums,left,right):

        while left < right:
        
            nums[left],nums[right] = nums[right],nums[left]
            left += 1
            right -= 1
        return nums



 