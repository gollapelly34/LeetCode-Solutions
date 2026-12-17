class Solution:
    def nextGreaterElement(self, nums1: list[int], nums2: list[int]) -> list[int]:




        stack = []
        d = {}
        for n in nums2:
            while stack and n > stack[-1]:
                t = stack.pop()
                d[t] = n
            stack.append(n)

        while len(stack) != 0:
            t = stack.pop()
            d[t] = -1
        res = []
        for n in nums1:
            res.append(d[n])
        return res


        """
        s = []
        ans = [-1]*len(nums1)
        
        for i in nums2:
            while s and i > s[-1]:
                x = s.pop()
                if x in nums1:
                    ans[nums1.index(x)] = i

            s.append(i)

        return ans
        """

        