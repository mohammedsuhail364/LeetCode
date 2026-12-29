class Solution:
    def reconstructQueue(self, people: list[list[int]]) -> list[list[int]]:
        # think of it like this 
        # need to put the k taller or equal people infront of the current one
        # sort the height by decending and k by ascending then insert the values into the res that works 
        # because short people does not affect the taller ones 
        # because k is based on the taller or equal peoples
        people.sort(key=lambda x:(-x[0],x[1]))
        res=[]
        for a in people:
            idx = a[1]
            res.insert(idx,a)
        return res