class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:
        visit=set()
        def bfs(i):
            q=deque([i])
            visit.add(i)
            while q:
                node = q.popleft()
                for nei in adj[node]:
                    if nei not in visit:
                        q.append(nei)
                        visit.add(nei)
        n=len(isConnected)
        adj=defaultdict(list)
        for i in range(n):
            for j in range(n):
                if i!=j and isConnected[i][j]:
                    adj[i].append(j)
                    adj[j].append(i)
        res=0
        for i in range(n):
            if i not in visit:
                bfs(i)
                res+=1
        return res