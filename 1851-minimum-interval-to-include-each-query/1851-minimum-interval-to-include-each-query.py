class Solution:
    def minInterval(self, intervals: list[list[int]], queries: list[int]) -> list[int]:

        intervals.sort()
        queries = sorted([(q,i) for i,q in enumerate(queries)])
        minHeap=[] # (distance,EndValue)
        res=[-1]*len(queries)
        i=0
        n=len(intervals)
        for q,idx in queries:
            while i<n and intervals[i][0]<=q:
                heappush(minHeap,(intervals[i][1]-intervals[i][0]+1,intervals[i][1]))
                i+=1
            while minHeap and minHeap[0][1]<q:
                heappop(minHeap)
            if minHeap:
                d = minHeap[0][0]
                res[idx]=d
        return res