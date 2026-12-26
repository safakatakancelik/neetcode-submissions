class Solution:
    def climbStairs(self, n: int) -> int:
        if n <= 2:
            return n
        
        # using fibonacci sequence
        ## sum of previous two numbers in the sequence gives the next number
        ### the unit of the number is the amount of ways

        # group a
        ## paths whose last move is 1-step away from n
        ### ways(n - 1)

        # group b
        ## paths whose last move is 2-step away from n
        ### ways(n - 2)

        # ways(n) = ways(n - 1) + ways(n - 2)

        two_step_back = 1
        one_step_back = 2
        for _ in range(3, n + 1):
            two_step_back, one_step_back = one_step_back, two_step_back + one_step_back
            ## two_step_back + one_step_back computes:
            ### ways to the next step
            ### ways(n) = ways(n - 2) + ways(n - 1)
        
        # after the loop one_step_back is the final calculation of ways(n)
        return one_step_back
