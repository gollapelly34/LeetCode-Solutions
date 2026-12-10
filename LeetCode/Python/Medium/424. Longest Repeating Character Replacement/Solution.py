class Solution:
    def characterReplacement(self, s: str, k: int) -> int:   

        left = 0
        maxi = 0
        freq = {}
        max_freq = 0
        for right in range(len(s)):
            ch = s[right]
            freq[ch] = freq.get(ch,0)+1
            max_freq = max(freq[ch],max_freq)
            while (right-left +1) - max_freq > k:
                freq[s[left]] -= 1
                left += 1
            maxi = max(maxi,right-left+1)
        return maxi

"""
        left = 0 
        maxi = 0
        max_freq = 0
        d = {}

        for right in range(len(s)):
            ch = s[right]
            d[ch] = d.get(ch,0) + 1
            max_freq = max(max_freq,d[ch])
            while (right - left + 1) - max_freq > k:
                d[s[left]] -= 1
                left += 1
            length = right - left + 1
            maxi = max(maxi,length)

        return maxi
        """
