class Solution:
    def maximumUnits(self, boxTypes: list[list[int]], truckSize: int) -> int:
        boxTypes.sort(key=lambda x:x[1],reverse=True)
        res=0
        for b,u in boxTypes:
            box = min(b,truckSize)
            res+=(box*u)
            if truckSize>=box:truckSize-=box
            else:break
        return res