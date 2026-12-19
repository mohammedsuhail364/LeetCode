class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        i=0
        n=len(s)
        for w in words:
            l=len(w)
            if i>=n:return True
            wor=s[i:i+l]
            if wor==w:
                i+=l
            else:return False
        return not i<n