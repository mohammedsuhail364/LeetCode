class Solution:
    def findContentChildren(self, g: list[int], s: list[int]) -> int:
        # sort the both arrays
        g.sort()
        s.sort()
        i=0
        j=0
        res=0
        while j<len(s):
            while i<len(g) and j<len(s) and s[j]< g[i]:
                j+=1
            if i<len(g) and j<len(s) and s[j]>=g[i]:
                res+=1
                i+=1
                j+=1
            if i==len(g) or j==len(s):break
        return res