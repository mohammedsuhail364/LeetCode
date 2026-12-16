class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        # refer the notes
        n=len(nums)
        left=[1]*n
        right=[1]*n
        for i in range(1,n):
            if nums[i]>=nums[i-1]:
                left[i]=left[i-1]+1
        for i in range(n-2,-1,-1):
            if nums[i]<=nums[i+1]:
                right[i]=right[i+1]+1
        # case 1 - just additional one number
        res=min(n,max(left)+1)
        # case 2 - connect the two side means left(max) + 1 + right(max)
        for i in range(1,n-1):
            if nums[i-1]<=nums[i+1]:
                res=max(res,left[i-1]+1+right[i+1])
        return res