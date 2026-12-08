class Solution:
    def findNumbers(self, nums: list[int]) -> int:
        count = 0
        for num in nums:
            digit = 0
            while num:
                temp  = num % 10
                digit += 1
                num = num // 10

            if digit % 2 == 0:
                count += 1

        return count

        """
        for i in nums:
            digits = len(str(i))
            if digits % 2 == 0:
                count += 1

        return count
        """