class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = len(temperatures) * [0]
        helper_stack = []

        for index, value in enumerate(temperatures):
            # If there are days to update and a warmer day is found 
            while helper_stack and value > helper_stack[-1][1]:
            ## The found value is the first warmer day for all items in the stack
            ## If no warmer day exists, no need to update, result list already contains 0s.

                # Store the index of the day to assign the difference
                index_earlier_day, _ = helper_stack.pop()

                # Index differences correspond to the number of days in between
                number_of_days_until_the_warmer_day = index - index_earlier_day
              
                # Update the result list with number of days until the warmer day              
                result[index_earlier_day] = index - index_earlier_day

            # Add the day to the stack
            helper_stack.append((index, value))

        return result