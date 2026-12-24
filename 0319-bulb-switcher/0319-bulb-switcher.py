class Solution:
    def bulbSwitch(self, n: int) -> int:
        # refer the editorial 
        # for every i th round we need to toggle the factor i 
        # at the end even toggle is off only number of toggle gets on
        # while seeing this perfect squares are the odd number of toggles
        return int(sqrt(n))