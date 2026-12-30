class Solution:
    def wiggleMaxLength(self, nums: list[int]) -> int:
        n=len(nums)
        memo={}
        def dfs(i,prev,is_up):
            if (i,prev,is_up) in memo:
                return memo[(i,prev,is_up)]
            if i>=n:return 0
            # skip the current one
            skip=dfs(i+1,prev,is_up)
            take=0
            if prev==-1:
                return 1+dfs(i+1,i,is_up)
            currDiff=nums[i]-nums[prev]
            if (currDiff<0 and not is_up)or(currDiff>0 and is_up):
                take=1+dfs(i+1,i,not is_up)
            memo[(i,prev,is_up)]= max(skip,take)
            return memo[(i,prev,is_up)]
        up=dfs(0,-1,True)
        down=dfs(0,-1,False)
        return max(up,down)