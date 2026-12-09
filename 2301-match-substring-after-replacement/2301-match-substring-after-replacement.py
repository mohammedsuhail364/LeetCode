class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
        # constraint is very less so we move to brute force
        # first map the replacements 
        n=len(s)
        m=len(sub)
        oldToNew=defaultdict(set)
        for p in mappings:
            oldToNew[p[0]].add(p[1])
        for i in range(n-m+1):
            for j in range(m):
                if s[i+j]!=sub[j] and s[i+j] not in oldToNew[sub[j]]:break
                if j==m-1:return True
        return False