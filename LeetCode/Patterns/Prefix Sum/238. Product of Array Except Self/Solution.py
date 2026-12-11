class Solution:
    def productExceptSelf(self, nums):

        n = len(nums)
        prefix = 1
        res = [1] * len(nums)
       
        for i in range(1,len(nums)):
            res[i] = prefix * nums[i-1]
            prefix = res[i]

        suffix = 1
        s = [1]*n
        for i in range(n-2,-1,-1):

           s[i] = suffix * nums[i+1]
           suffix = s[i]

        for i in range(n):
            res[i] = res[i] * s[i]
        return res
   
        







        """
        answer = [1] * len(nums)

        product = 1

        for i in range(len(nums)):
            answer[i] = product
            product = product * nums[i]

        product = 1

        for i in range(len(nums) - 1, -1, -1):
            answer[i] = answer[i] * product
            product = product * nums[i]

        return answer
        """