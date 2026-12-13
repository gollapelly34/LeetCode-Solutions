class Solution:
    def minimumAverage(self, nums: List[int]) -> float:
        nums.sort()
        left = 0
        right = len(nums)-1
        res = []
        while(left<=right):
            if nums:

                mid = ( nums[left] + nums[right]) / 2

                left += 1
                right -= 1
            res.append(mid)

        return min(res)



        


    
        