from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c = Counter(nums)
        n = len(nums)
        a = [0] * (n + 1)
        result = []

        for x, y in c.items():
            if a[y] == 0:
                a[y] = [x]
            else:
                a[y].append(x)

        while k > 0:
            n -= 1
            if a[n] == 0:
                continue
            else:
                for value in a[n]:
                    result.append(value)
                    k -= 1

        return result