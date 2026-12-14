from sortedcontainers import SortedList

class SummaryRanges:

    def __init__(self):
        self.ranges=SortedList()
        self.seen=set()

    def addNum(self, value: int) -> None:
        if value in self.seen:return
        self.ranges.add(value)
        self.seen.add(value)

    def getIntervals(self) -> list[list[int]]:
        res=[]
        s,e=-1,-1
        flag=False
        n=len(self.ranges)
        for i in range(len(self.ranges)):
            if s==-1:
                s=self.ranges[i] 
            e=self.ranges[i]

            if i+1<n and self.ranges[i]+1==self.ranges[i+1]:
                continue
            res.append([s,e])
            s=-1
        return res


# Your SummaryRanges object will be instantiated and called as such:
# obj = SummaryRanges()
# obj.addNum(value)
# param_2 = obj.getIntervals()