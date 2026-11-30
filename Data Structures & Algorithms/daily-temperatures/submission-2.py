class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        days_until_warmer = [0] * len(temperatures)
        if len(set(temperatures)) == 1:
            return days_until_warmer
        stack = []
        for day, temp in enumerate(temperatures):
            while stack and temperatures[stack[-1]] < temp:
                previous_day = stack.pop()
                days_until_warmer[previous_day] = day - previous_day
            stack.append(day)
        return days_until_warmer
