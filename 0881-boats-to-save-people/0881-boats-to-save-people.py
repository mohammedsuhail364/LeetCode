class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        people.sort(reverse=True)
        res=0
        i=0
        n=len(people)
        j=n-1
        while i<=j:
            if people[i]+people[j]<=limit:
                i+=1
                j-=1
            else:
                i+=1
            res+=1


        return res