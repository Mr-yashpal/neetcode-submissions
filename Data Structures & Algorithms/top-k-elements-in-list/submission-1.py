from collections import Counter

class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        c = Counter(nums)#Counter({3: 3, 2: 2, 1: 1})
        # print(c)
        n = len(nums)
        a = [0] * (n + 1)
        result = []

        for x, y in c.items():
            a[y] = x
        
        while k != 0:
            n -= 1
            if a[n] == 0:
                continue
            else:
                k -= 1
                result.append(a[n])

        return result

