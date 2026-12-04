from collections import defaultdict

class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        d = defaultdict(list)

        for i, x in enumerate(strs):
            d[tuple(sorted(x))].append(x)    

        return list(d.values())

