class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        l = 0
        arr = [0] * 26
        max_freq = 0

        for r in range(len(s)):
            idx = ord(s[r]) - ord('A')
            arr[idx] += 1

            if arr[idx] > max_freq:
                max_freq = arr[idx]

            if k < r - l + 1 - max_freq:
                arr[ord(s[l]) - ord('A')] -= 1
                l += 1
                    
        return len(s) - l