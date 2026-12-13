class Solution:
    def replaceDigits(self, s: str) -> str:
        s = list(s)
        n=len(s)
        for i in range(0,len(s),2):
            c = s[i]
            if i+1>=n:continue
            d = s[i+1]
            s[i+1]=chr(ord(c)+int(d))
        return ''.join(s)