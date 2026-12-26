from math import factorial

class Solution:
    def climbStairs(self, n: int) -> int:
        distinct_ways = 0

        # how many 2 steps I can take at max
        max_2 = n // 2

        while max_2 >= 0:
            # amount of 2 steps
            two_steps = max_2

            # amount of 1 steps
            one_steps = n - (two_steps * 2)

            # permutations with repetitions
            permutations = factorial(two_steps + one_steps) // (factorial(two_steps) * factorial(one_steps))

            # append to total distinct ways
            distinct_ways += permutations

            # decrease the 2 steps count for the next loop
            max_2 -= 1

        return int(distinct_ways)

        