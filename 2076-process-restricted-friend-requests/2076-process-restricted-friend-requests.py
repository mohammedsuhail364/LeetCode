class Solution:
    def friendRequests(self, n: int, restrictions: list[list[int]], requests: list[list[int]]) -> list[bool]:
        parent=list(range(n))
        # this question is basically a union find one
        def find(x):
            while x!=parent[x]:
                parent[x]=parent[parent[x]] # path compression
                x=parent[x]
            return x
        res=[]
        for u,v in requests:
            pu,pv = find(u),find(v)
            if pu==pv:
                res.append(True)
                continue
            ok=True
            for x,y in restrictions:
                px,py=find(x),find(y)
                if (px==pu and py==pv) or (px==pv and py==pu):
                    ok=False 
                    break
            if ok:
                parent[pu]=pv
            res.append(ok)
        return res