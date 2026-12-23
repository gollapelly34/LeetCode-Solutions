class Solution:
    def isCircularSentence(self, sentence: str) -> bool:
        s = sentence.split()
        
        for i in range(0,len(s)):
            l = len(s[i])
            end = s[i][l-1]

            index = (i+1)% len(s)

            if not s[index].startswith(end):
                return False
        return True
            