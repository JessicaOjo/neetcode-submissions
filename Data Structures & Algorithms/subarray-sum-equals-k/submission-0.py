class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        from collections import Counter
        
        frequency = {0: 1}
        prefix_sum = 0
        count = 0

        for value in nums:
            prefix_sum += value
            count += frequency.get(prefix_sum - k, 0)
            frequency[prefix_sum] = frequency.get(prefix_sum, 0) + 1
        return count

