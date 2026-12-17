class Solution:
    def nextGreaterElements(self, nums: list[int]) -> list[int]:
        stack = []
        d = {}

        for i in range(len(nums)*2):
            index = i%len(nums)
            while stack and nums[index]>nums[stack[-1]]:
                t = stack.pop()
                d[t] = nums[index]

            stack.append(index)

        while stack:
            if stack[-1] not in d:
                t = stack.pop()
                d[t]=-1
            else:
                stack.pop()

        res = []
        for i in range(len(nums)):
            res.append(d[i])

        return res