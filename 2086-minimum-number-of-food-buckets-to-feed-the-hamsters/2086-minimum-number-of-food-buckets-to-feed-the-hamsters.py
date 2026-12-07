class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        # refer the editorial
        hamsters = list(hamsters)
        n=len(hamsters)
        i=ans=0
        while i<n:
            if hamsters[i]=="H":
                if i+1<n and hamsters[i+1]==".":
                    ans+=1
                    i+=2 # skip two position not need because of this placement
                elif i-1>=0 and hamsters[i-1]==".":
                    ans+=1
                else:
                    return -1

            i+=1
        return ans