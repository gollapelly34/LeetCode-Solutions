class Solution:
    def trap(self, height: list[int]) -> int:
        stack = []
        count = 0
        for i in range(len(height)):
            while stack and height[i] > height[stack[-1]]:
                curr = height[stack.pop()]

                if not stack:
                    break
                else:
                    width = i - stack[-1] - 1
                    h = min(height[i],height[stack[-1]]) - curr
                

                    count += width*h
            stack.append(i)



        return count
        