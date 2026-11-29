class Trie:
    def __init__(self):
        self.children={}
        self.word=None
    def insert(self,word):
        cur=self
        for w in word:
            if w not in cur.children:
                cur.children[w]=Trie()
            cur=cur.children[w]
        cur.word=word
class Solution:
    def findWords(self, board: list[list[str]], words: list[str]) -> list[str]:
        trie=Trie()
        for word in words:
            trie.insert(word)
        ROWS=len(board)
        COLS=len(board[0])
        res=set()
        visit=set()
        def dfs(r,c,node):
            if r<0 or c<0 or r>=ROWS or c>=COLS or (r,c) in visit or board[r][c] not in node.children:
                return
            node = node.children[board[r][c]]
            visit.add((r,c))
            if node.word:
                res.add(node.word)
            dfs(r+1,c,node)
            dfs(r,c+1,node)
            dfs(r-1,c,node)
            dfs(r,c-1,node)
            visit.remove((r,c))

        for r in range(ROWS):
            for c in range(COLS):
                dfs(r,c,trie)
        return list(res)