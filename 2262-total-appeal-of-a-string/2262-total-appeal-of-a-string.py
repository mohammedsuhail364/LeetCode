class Solution:
    def appealSum(self, s: str) -> int:
        # looks like prefix problem
        # refer the editorial 
        # need to find the left and right window this i th position contributes
        last=[-1]*26
        res=0
        n=len(s)
        for i,ch in enumerate(s):
            idx = ord(ch)-ord("a")
            left = i - last[idx]
            right = n - i
            res+=(left*right)
            last[idx]=i
        return res