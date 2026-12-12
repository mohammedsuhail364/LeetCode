class Solution:
    def maxEvents(self, events: list[list[int]]) -> int:
        day=1
        i=0
        events.sort()
        minHeap=[]
        n=len(events)
        res=0
        while i<n or minHeap:
            # what are the events happened on that day
            while i<n and events[i][0]==day:
                heappush(minHeap,events[i][1])
                i+=1
            # remove the old expired events
            while minHeap and minHeap[0]<day:
                heappop(minHeap)
            # find the event which is done on this day
            if minHeap:
                heappop(minHeap)
                res+=1
            day+=1
        return res