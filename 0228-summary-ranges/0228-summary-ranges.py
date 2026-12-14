class Solution:
    def summaryRanges(self, nums: list[int]) -> list[str]:
        res=[]
        s,e=-inf,-inf
        flag=False
        n=len(nums)
        for i in range(len(nums)):
            if s==-inf:
                s=nums[i] 
            e=nums[i]

            if i+1<n and nums[i]+1==nums[i+1]:
                continue
            if s==e:
                res.append(str(s))
            else:
                res.append(str(s)+"->"+str(e))
            s=-inf
        return res