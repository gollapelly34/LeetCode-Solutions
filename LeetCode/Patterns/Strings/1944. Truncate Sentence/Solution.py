class Solution:
    def truncateSentence(self, s: str, k: int) -> str:
        res = s.split()
        l = res[:k]
        return " ".join(l)

        