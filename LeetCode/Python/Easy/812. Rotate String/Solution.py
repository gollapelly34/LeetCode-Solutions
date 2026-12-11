class Solution:
    def rotateString(self, s: str, goal: str) -> bool:
        if len(goal) != len(s):
            return False
        res = s+s
       
        if goal in res:
            return True
        
        return False
        


        