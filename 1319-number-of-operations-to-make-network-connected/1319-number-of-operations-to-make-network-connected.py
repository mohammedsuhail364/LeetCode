class Solution:
    def makeConnected(self, n: int, connections: list[list[int]]) -> int:
        # this question basically check we need to connect the disconnected computers to the connected ones
        # n-1 > connections.lenght() return -1 else we have a answer
        if n-1>len(connections):return -1
        def bfs(i):
            visit.add(i)
            q=deque([i])
            while q:
                node = q.popleft()
                for nei in adj[node]:
                    if nei not in visit:
                        q.append(nei)
                        visit.add(nei)

        adj=defaultdict(list)
        for a,b in connections:
            adj[a].append(b)
            adj[b].append(a)
        visit=set()
        connectedComponents=0
        for i in range(n):
            if i not in visit:
                bfs(i)
                connectedComponents+=1
        return connectedComponents-1 # needed this many edges