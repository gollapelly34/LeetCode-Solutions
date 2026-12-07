class Solution:
    def removeDuplicates(self, nums: list[int]) -> int:
        start = 0
        for i in range(len(nums)):
            if nums[i] != nums[start]:
                start += 1
                nums[i],nums[start] = nums[start] ,nums[i]
        return start + 1
        """
        if len(nums) == 0:
            return 0
        k = 1
        for i in range(1,len(nums)):
            if nums[i] != nums[i-1]:
                nums[k] = nums[i]
                k+= 1

        return k
        """

