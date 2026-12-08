class Solution:
    def minimumAverageDifference(self, nums: list[int]) -> int:
        total=sum(nums)
        n=len(nums)
        res=inf
        idx=-1
        left = 0
        for i in range(len(nums)):
            left += nums[i]
            right = total-left
            if right > 0 and (n-i-1) > 0:
                diff = abs(left//(i+1) - right//(n-i-1))
            else:
                diff = left//(i+1)
            if res>diff:
                idx=i
                res=diff
        return idx