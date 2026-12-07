class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        #convert a character list into string we use the  "".join(l)

        #optimal approach 
        if not strs:
            return ""
        prefix = strs[0]
        i = 1
        for i in range(1,len(strs)):
            while not strs[i].startswith(prefix):
                prefix = prefix[:-1]
                if prefix == "":
                    return ""
        return prefix


        """

        target = strs[0]
        l = []
        for i in target:
            l.append(i)
            ch="".join(l)
            flag = 1
            for j in range(1,len(strs)):
                if not strs[j].startswith(ch):
                    flag = 0
                    break
            if flag == 0:
                l.pop()
                return "".join(l)
        return "".join(l)
        """


