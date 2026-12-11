class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        d = {}
        maxL = 0

        for r in range(len(s)):
            if s[r] in d:
                l = max(l, d[s[r]] + 1)
            
            maxL = max(maxL, r - l + 1)
            d[s[r]] = r
            
        return maxL

        