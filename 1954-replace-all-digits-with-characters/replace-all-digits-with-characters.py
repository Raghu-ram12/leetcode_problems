class Solution:

    def replaceDigits(self, s: str) -> str:

        n=len(s) 
        result=""
        for i in range(1,n,2):
            result+=s[i-1]+chr(ord(s[i-1])+int(s[i]))
            print(result)
        
        if len(result)!=len(s):
            return result+s[-1]
        else:
            return result
        