class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        maxLen = 0
        arr = [0] * 26

        for r in range(len(s)):
            arr[ord(s[r]) - ord('A')] += 1

            if k < sum(arr) - max(arr):
                arr[ord(s[l]) - ord('A')] -= 1
                l += 1
                    
            maxLen = max(maxLen, r - l + 1)
            
        return maxLen