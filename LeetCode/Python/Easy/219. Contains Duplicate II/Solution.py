class Solution:
    def containsNearbyDuplicate(self, nums: list[int], k: int) -> bool:
        d = {}
        for i in range(len(nums)):
            if nums[i] in d:
                if i-d[nums[i]] <= k:
                    return True
            d[nums[i]] = i
        return False