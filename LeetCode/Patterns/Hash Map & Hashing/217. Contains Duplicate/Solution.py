class Solution:
    def containsDuplicate(self, nums: list[int]) -> bool:
        d = {}
        max_freq = 0
        for i in range(len(nums)):
            num = nums[i]
            d[num] = d.get(num,0)+1
            max_freq = max(d[num],max_freq)

        if max_freq >=2:
            return True
        else:
            return False
        
           
        








"""

        seen  = set()
        for num in nums:
            if num in seen:
                return True
            seen.add(num)
        return False

        """
            
        