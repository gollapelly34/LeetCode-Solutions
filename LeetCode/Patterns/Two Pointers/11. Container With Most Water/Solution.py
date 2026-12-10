class Solution:
    def maxArea(self, height: list[int]) -> int:

        l = 0
        r = len(height)-1
        maxi=0
        while(l<r):
            width = r-l
            curr = min(height[l],height[r])
            maxi = max(maxi,width*curr)
            if height[l]<= height[r]:
                l += 1
            else:
                r -= 1
        return maxi

        


        """
        left = 0
        right = len(height)-1
        max_area = 0
        while left < right:
            width = right - left
            h = min(height[right],height[left])
            area = width * h
            max_area = max(area,max_area)
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return max_area
        """

            l = 0
            r = len(height)-1
            maxi=0
            while(l<r):
                width = r-l
                curr = min(height[l],height[r])
                maxi = max(maxi,width*curr)
                if height[l]<= height[r]:
                    l += 1
                else:
                    r -= 1
            return maxi

        