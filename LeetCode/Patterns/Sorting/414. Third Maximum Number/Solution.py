class Solution:
    def thirdMax(self, nums: list[int]) -> int:

        s = set(nums)
        unique = sorted(s,reverse = True)
        if len(unique) >= 3:
            return unique[2]
        return unique[0]
      