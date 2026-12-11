class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        l = 0
        d = {}
        maxL = 0

        for r in range(0, len(s)):
            if s[r] in d:
                for i in range(l, d[s[r]] + 1):
                    d.pop(s[l])
                    l += 1
            else:
                maxL = max(maxL, r - l + 1)
            d[s[r]] = r
            
        return maxL