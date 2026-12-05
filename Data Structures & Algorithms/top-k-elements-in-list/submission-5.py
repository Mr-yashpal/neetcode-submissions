from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c = Counter(nums)
        a = [[] for _ in range(max(c.values()) + 1)]
        result = []

        for x, y in c.items():
            a[y].append(x)

        for i in range(len(a) - 1, 0, -1):
            for value in a[i]:
                result.append(value)

                if k == len(result):
                    return result


        return result