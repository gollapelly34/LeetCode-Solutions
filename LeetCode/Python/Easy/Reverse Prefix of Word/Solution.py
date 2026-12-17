class Solution:
    def reversePrefix(self, word: str, ch: str) -> str:
        if ch not in word:
            return word
        stack = []
        i = 0
        while i < len(word):
            if word[i] == ch:
                stack.append(word[i])
                break
            stack.append(word[i])
            i += 1
        l = []
        while stack:
            l.append(stack.pop())
        i += 1
        while i < len(word):
            l.append(word[i])
            i += 1
        return "".join(l)
