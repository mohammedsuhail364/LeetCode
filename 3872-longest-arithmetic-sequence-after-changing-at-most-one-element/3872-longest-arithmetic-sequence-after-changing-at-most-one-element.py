class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:
        # looks like prefix and suffix
        n=len(nums)
        left=[1]*n
        left[1]=2
        right=[1]*n
        right[n-2]=2
        for i in range(2,n):
            if nums[i]-nums[i-1]==nums[i-1]-nums[i-2]:
                left[i]=left[i-1]+1
            else:
                left[i]=2
        for i in range(n-3,-1,-1):
            if nums[i]-nums[i+1]==nums[i+1]-nums[i+2]:
                right[i]=right[i+1]+1
            else:
                right[i]=2
        # case 1: just increase only one value
        res=min(n,max(left)+1)
        # case 2: replace one value connects the left side and right side
        for i in range(1,n-1):
            gap=nums[i+1]-nums[i-1]
            if gap%2!=0:
                continue
            d=gap//2
            l,r=1,1
            if i-2>=0 and nums[i-1]-nums[i-2]==d:l=left[i-1]
            if i+2<n and nums[i+2]-nums[i+1]==d:r=right[i+1]
            res=max(res,l+1+r)
        return res