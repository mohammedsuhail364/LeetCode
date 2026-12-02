class Solution:
    def smallestStringWithSwaps(self, s: str, pairs: list[list[int]]) -> str:
        # this problem is under the union find 
        # group the connected components 
        # sort the connected component letters
        # add in the res
        n=len(s)
        rank=[1 for i in range(n)]
        parent=[i for i in range(n)]
        def find(x):
            while parent[x]!=x:
                parent[x]=parent[parent[x]]
                x=parent[x]
            return x
        def union(x,y):
            px,py = find(x),find(y)
            if px==py:return
            if px<py:
                px,py=py,px
            parent[py]= px
            rank[px]+=1
        for x,y in pairs:
            union(x,y)
        groups = defaultdict(list)
        for i in range(n):
            groups[find(i)].append(i)
        res=[""]*n
        for idx in groups.values():
            chars = sorted(s[i] for i in idx)
            for i,c in zip(idx,chars):
                res[i]=c
        return ''.join(res)