class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:
        def bfs(row,col):
            start=[row,col]
            end=[row,col]
            visit.add((row,col))
            q=deque([(row,col)])
            while q:
                r,c = q.popleft()
                end[0]=max(end[0],r)
                end[1]=max(end[1],c)
                for nr,nc in [(r+1,c),(r-1,c),(r,c+1),(r,c-1)]:
                    if 0<=nr<ROWS and 0<=nc<COLS and (nr,nc) not in visit and land[nr][nc]:
                        q.append((nr,nc))
                        visit.add((nr,nc))
            start.extend(end)
            res.append(start)

        ROWS,COLS=len(land),len(land[0])
        visit=set()
        res=[]
        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) not in visit and land[r][c]:
                    bfs(r,c)
        return res