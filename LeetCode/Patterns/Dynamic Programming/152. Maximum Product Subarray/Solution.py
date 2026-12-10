class Solution:
    def maxProduct(self, nums: list[int]) -> int:
        curr_prod = 1
        maxi = nums[0]
        mini = nums[0]
        ans = nums[0]
        for i in range(1,len(nums)):
            if nums[i] < 0:
                maxi,mini = mini,maxi
            maxi = max(maxi * nums[i],nums[i])
            mini = max(mini * nums[i],nums[i])

            ans = max(maxi,ans)
        return ans


        













        """
        res = max(nums)
        curr = cur_min = 1
        for n in nums:
            temp = curr * n
            curr = max(temp, cur_min * n, n)
            cur_min = min(temp, cur_min * n, n)

            res = max(res, curr)
        
        return res
        """

        