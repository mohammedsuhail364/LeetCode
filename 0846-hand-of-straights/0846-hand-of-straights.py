from collections import Counter
class Solution:
    def isNStraightHand(self, hand: list[int], groupSize: int) -> bool:
        if len(hand)%groupSize!=0:return False
        hand.sort()
        freq=Counter(hand)
        k=0
        while freq and k<len(hand):
            v=hand[k]
            
            if not freq[v]>0:
                k+=1
                continue
            freq[v]-=1
            if freq[v]==0:del freq[v]
            for x in range(groupSize-1):
                nextNum = v+x+1
                if not freq[nextNum]>0:
                    return False
                freq[nextNum]-=1
                if freq[nextNum]==0:del freq[nextNum]
        return True