class Solution:
    def findSpecialInteger(self, arr: list[int]) -> int:
        n = len(arr)
        half = n//4
        for i in range(n-half):
            if arr[i] == arr[i+half]:
                return arr[i]
        