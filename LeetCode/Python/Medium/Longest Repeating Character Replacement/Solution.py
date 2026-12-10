class Solution:
    def characterReplacement(self, s: str, k: int) -> int:         
        left = 0 
        maxi = 0
        count = 0
        for right in range(len(s)):
            if s[right] == "A":
                count += 1
                
            while count>k:
                if s[left] == "A" or s[left]=="B":
                    count -= 1
                left += 1
            length = right - left + 1
            maxi = max(maxi,length)

        return maxi
