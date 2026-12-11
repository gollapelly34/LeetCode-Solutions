class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        res = s+s
       
        if goal in res:
            return True
        else:
            return False
        


        