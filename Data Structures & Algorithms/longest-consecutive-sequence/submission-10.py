class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        d = collections.defaultdict(int)
        length = 0

        for num in nums:
            if not d[num]:
                d[num] = d[num - 1] + d[num + 1] + 1
                d[num - d[num - 1]] = d[num]
                d[num + d[num + 1]] = d[num]
                length = max(length, d[num])
        
        return length