class Solution:
    def removeOuterParentheses(self, s: str) -> str:
        l = []
        count = 0
        for i in s:
            if i=="(":
                if count > 0:
                    l.append(i)
                count += 1
            else:
                count -= 1
                if count > 0:
                    l.append(i)
        return "".join(l)



        