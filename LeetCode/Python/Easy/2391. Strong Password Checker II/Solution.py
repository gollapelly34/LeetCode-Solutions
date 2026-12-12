class Solution:
    def strongPasswordCheckerII(self, password: str) -> bool:

        if len(password)<8:
            return False
        symbols = "!@#$%^&*()-+"

        lcase = False
        ucase = False
        digit = False
        special = False
        for i in range(len(password)):
            if password[i].islower():
                lcase =  True
            if password[i].isupper():
                ucase =  True
            if password[i].isdigit():
                digit = True
            if password[i] in symbols:
                special =  True
            if i+1<len(password) and password[i] == password[i+1]:
                return False
        return lcase and ucase and digit and special

       