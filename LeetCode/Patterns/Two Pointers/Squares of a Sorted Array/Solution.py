class Solution:
    def sortedSquares(self, nums: list[int]) -> list[int]:
        for num in range(len(nums)):
            nums[num] = nums[num] * nums[num]
        nums.sort()

        return nums
        
        