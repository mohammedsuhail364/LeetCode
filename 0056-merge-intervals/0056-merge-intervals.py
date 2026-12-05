class Solution:
    def merge(self, intervals: list[list[int]]) -> list[list[int]]:
        intervals.sort()
        stack=[]
        for s,e in intervals:
            if stack and (stack[-1][0]<=s<=stack[-1][1] or stack[-1][0]<=e<=stack[-1][1]):
                s1,e1 = stack.pop()
                new_s=min(s,s1)
                new_e=max(e1,e)
                stack.append([new_s,new_e])
            else:
                stack.append([s,e])
        return stack