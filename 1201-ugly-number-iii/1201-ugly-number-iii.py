class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab=math.lcm(a,b)
        bc=lcm(b,c)
        ac=lcm(a,c)
        abc=lcm(ab,c)
        def f(x):
            return (x//a+x//b+x//c-x//ab-x//bc-x//ac+x//abc)
        lo=1
        hi=2*10**9
        while lo<hi:
            mid=(lo+hi)//2
            if f(mid)>=n:
                hi=mid
            else:
                lo=mid+1
        return lo
        # brute force gives TLE
        # so need to think of log solution -> Binary Search
        # some math involved 
        # to write a function that gives how many ugly numbers in that range
        # and implement the base template of binary search
        """
        Example: a = 2, b = 3, c = 5, and x = 30

        We want f(30): how many numbers in [1, 30] are divisible by 2, 3, or 5?

        Step 1: Count each set separately

        A (divisible by 2): ⌊30/2⌋ = 15 numbers (2, 4, 6, ..., 30)
        B (divisible by 3): ⌊30/3⌋ = 10 numbers (3, 6, 9, ..., 30)
        C (divisible by 5): ⌊30/5⌋ = 6 numbers (5, 10, 15, ..., 30)

        Sum so far: 15 + 10 + 6 = 31

        But there are only 30 numbers in [1, 30], so this is clearly too many. We double-counted.

        Step 2: Why we over-counted

        Take the number 6. It's divisible by 2 and 3, so it appears in A and in B. Our sum counted it twice, but it should count once.

        The numbers counted twice (or more) are the ones divisible by two of the values:

        Divisible by both 2 and 3 means divisible by lcm(2,3) = 6: ⌊30/6⌋ = 5 numbers (6, 12, 18, 24, 30)
        Divisible by both 2 and 5 means divisible by lcm(2,5) = 10: ⌊30/10⌋ = 3 numbers (10, 20, 30)
        Divisible by both 3 and 5 means divisible by lcm(3,5) = 15: ⌊30/15⌋ = 2 numbers (15, 30)

        Subtract these: 31 − 5 − 3 − 2 = 21

        Step 3: Why we subtracted too much

        Look at the number 30. It's divisible by 2, 3, and 5, so let's track how many times it was counted:

        Step	Effect on 30's count
        Added in A, B, C	+3
        Subtracted in A∩B, A∩C, B∩C	−3
        Net	0

        But 30 should be counted exactly once! We added it 3 times, then removed it 3 times, so it vanished completely. The same happens to every number divisible by all three.

        Fix: add back the numbers divisible by lcm(2,3,5) = 30: ⌊30/30⌋ = 1 number.

        21 + 1 = 22

        Step 4: Verify by brute force

        The numbers in [1, 30] not divisible by 2, 3, or 5 are: 1, 7, 11, 13, 17, 19, 23, 29. That's 8 numbers.

        30 − 8 = 22 ✓

        The pattern, tracking each number's count

        This is why the signs alternate +, −, +. Here's how many times each type of number is counted at each stage:

        Number type	Example	After + singles	After − pairs	After + triple	Correct?
        Divisible by exactly one	2	1	1	1	✓
        Divisible by exactly two	6	2	2 − 1 = 1	1	✓
        Divisible by all three	30	3	3 − 3 = 0	0 + 1 = 1	✓

        Each step corrects the mistake of the previous step, and every number ends up counted exactly once.
        """