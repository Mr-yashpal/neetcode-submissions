from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c = Counter(nums)
        n = len(nums)
        a = [[] for _ in range(n + 1)]
        result = []

        for x, y in c.items():
            a[y].append(x)

        for i in range(n, 0, -1):
            for value in a[i]:
                result.append(value)
                k -= 1
            
            if k == 0:
                break

        return result