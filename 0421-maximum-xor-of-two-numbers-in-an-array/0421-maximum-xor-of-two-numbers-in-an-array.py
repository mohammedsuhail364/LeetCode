class Trie:
    def __init__(self):
        self.children=[None,None] #[0,1]
    def insert(self,n):
        cur=self
        for i in range(31,-1,-1):
            b = n>>i & 1
            if cur.children[b] is None:
                cur.children[b]=Trie()
            cur=cur.children[b]
    def getMax(self,n):
        cur=self
        res=0
        for i in range(31,-1,-1):
            b = n>>i & 1
            want = 1 - b
            if cur.children[want] is not None:
                res |= 1<<i 
                cur = cur.children[want]
            else:
                cur = cur.children[b]
        return res
class Solution:
    def findMaximumXOR(self, nums: List[int]) -> int:
        root=Trie()
        for n in nums:
            root.insert(n)
        res=0
        for n in nums:
            max_val = root.getMax(n)
            res=max(res,max_val)
        return res
        
