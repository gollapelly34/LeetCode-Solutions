class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:
        stack = []
        max_area = 0
        n = len(heights)

        for i in range(n+1):
            if i==n:
                cur = 0
            else:
                cur = heights[i]

            while stack and cur<heights[stack[-1]]:
                index = stack.pop()

                height = heights[index]

                if not stack:
                    width = i
                else:
                    width = i - stack[-1]-1

                area = height * width
                max_area = max(max_area,area)

            if i<n:
                stack.append(i)

        return max_area
            

       

        

"""

        stack = []
        max_area = 0

        for i in range(len(heights)):
            while stack and heights[stack[-1]] > heights[i]:
                h = heights[stack.pop()]

                if stack:
                    width = i - stack[-1] - 1
                else:
                    width = i

                area = h * width

                if area > max_area:
                    max_area = area

            stack.append(i)

        while stack:
            h = heights[stack.pop()]

            if stack:
                width = len(heights) - stack[-1] - 1
            else:
                width = len(heights)

            area = h * width

            if area > max_area:
                max_area = area

        return max_area
        """