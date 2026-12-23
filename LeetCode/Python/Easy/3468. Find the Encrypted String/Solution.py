class Solution:
    def getEncryptedString(self, s: str, k: int) -> str:
     
        duplicate = s
        n = len(s)
        res = []
        for i in range(len(s)):
            index = (i+k)%n
            res.append(duplicate[index])
        return "".join(res)

        