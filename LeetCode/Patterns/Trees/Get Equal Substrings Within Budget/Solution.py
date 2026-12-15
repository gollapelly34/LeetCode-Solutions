class Solution:
    def equalSubstring(self, s: str, t: str, maxCost: int) -> int:
        left = 0
        curr_cost = 0
        maxi = 0
        for right in range(len(s)):
            curr_cost += abs(ord(s[right]) - ord(t[right]))

            while curr_cost > maxCost:
                curr_cost -= abs(ord(s[left]) - ord(t[left]))
                left += 1
            maxi = max(maxi, right-left+1)

        return maxi

                
            
        