class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        # looks like graph problem
        # the final value matters
        # bruteforce may be tle
        valToidx={}
        idxToVal={}
        for idx,n in enumerate(nums):
            valToidx[n]=idx
            idxToVal[idx]=n
        for old,new in operations:
            idx=valToidx[old]
            valToidx[new]=idx
            idxToVal[idx]=new
        res=[0]*len(nums)
        for idx,val in idxToVal.items():
            res[idx]=val
        return res