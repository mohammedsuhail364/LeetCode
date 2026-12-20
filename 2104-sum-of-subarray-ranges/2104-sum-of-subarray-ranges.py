class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        # brute force works here but need to optimize this 
        # before get into the sol we need to know the next greater element,next smaller element as well previous things also 
        # refer this leetcode question 907
        n=len(nums)
        stack=[]
        def nextSmallerElements():
            stack.clear()
            nse=[n]*n
            for i in range(n):
                while stack and nums[stack[-1]]>nums[i]:
                    idx=stack.pop()
                    nse[idx]=i
                stack.append(i)
            return nse

        def nextGreaterElements():
            stack.clear()
            nge=[n]*n
            for i in range(n):
                while stack and nums[stack[-1]]<nums[i]:
                    idx=stack.pop()
                    nge[idx]=i
                stack.append(i)
            return nge

        def previousSmallerOrEqualElements():
            stack.clear()
            pse=[-1]*n
            for i in range(n):
                while stack and nums[stack[-1]]>nums[i]:
                    stack.pop()
                if stack:
                    pse[i]=stack[-1]
                stack.append(i)
            return pse
        def previousGreaterOrEqualElements():
            stack.clear()
            pge=[-1]*n
            for i in range(n):
                while stack and nums[stack[-1]]<nums[i]:
                    stack.pop()
                if stack:
                    pge[i]=stack[-1]
                stack.append(i)
            return pge

        pse=previousSmallerOrEqualElements()
        nse=nextSmallerElements()
        pge=previousGreaterOrEqualElements()
        nge=nextGreaterElements()
        # first find the subarray minimums
        min_val=0
        for i in range(len(nums)):
            left = i-pse[i]
            right=nse[i]-i
            min_val+=(nums[i]*left*right)
        # then find the subarray maximums
        max_val=0
        for i in range(len(nums)):
            left = i-pge[i]
            right=nge[i]-i
            max_val+=(nums[i]*left*right)
        
        
        return max_val-min_val