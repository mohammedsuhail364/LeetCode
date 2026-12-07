class Solution:
    def findMinArrowShots(self, points: list[list[int]]) -> int:
        # just to find the intersection points if the intervals are intersect then the arrow reduces 
        # if no intersections need n arrows
        res=len(points)
        points.sort()
        prev = points[0]
        for s,e in points[1:]:
            if prev[-1]>=s:
                res-=1
                prev=[s,min(prev[-1],e)]
            else:prev=[s,e]
        return res