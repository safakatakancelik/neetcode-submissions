class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = len(temperatures) * [0]
        helper_stack = []

        for index, value in enumerate(temperatures):
            while helper_stack and value > helper_stack[-1][1]:
                index_earlier_day, _ = helper_stack.pop()
                result[index_earlier_day] = index - index_earlier_day 


            helper_stack.append((index, value))

        return result