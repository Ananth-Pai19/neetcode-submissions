from collections import defaultdict

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = defaultdict(int)
        for num in nums:
            seen[num] += 1
        sorted_list = sorted(list(seen.keys()), key=lambda key: seen[key], reverse=True)
        return [sorted_list[i] for i in range(k)]