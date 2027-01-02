class Solution:
    def secondHighest(self, s: str) -> int:
        nums=[]
        seen=set()
        for i in s:
            if i.isdigit() and i not in seen:
                seen.add(i)
                heappush(nums,-int(i))
        if len(nums)>1:
            heappop(nums)
            return -heappop(nums)
        return -1