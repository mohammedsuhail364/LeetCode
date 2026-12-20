class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        res=0
        for i in range(len(nums)):
            mi=nums[i]
            ma=nums[i]
            for j in range(i,len(nums)):
                mi=min(mi,nums[j])
                ma=max(ma,nums[j])
                res+=(ma-mi)
        return res