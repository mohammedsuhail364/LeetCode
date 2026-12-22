class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        freq = Counter(s)
        total = len(freq)
        if total<=k:return 0
        f = sorted(freq.items(),key=lambda x:x[1])
        res=0
        for i in range(len(f)-k):
            res+=f[i][1]
        return res