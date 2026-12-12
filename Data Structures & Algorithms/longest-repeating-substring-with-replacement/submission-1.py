class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        l = 0
        maxLen = 0
        arr = [0] * 26
        distC = 0 #distinct character
        distCF = 0 #distinct character frequency
        kF = 0

        for r in range(len(s)):
            distCF = max(arr)
            kF = sum(arr) - distCF
            distC = arr.index(distCF) + ord('A')

            if ord(s[r]) != distC:

                if k <= kF:
                    while ord(s[l]) == distC:
                        arr[ord(s[l]) - ord('A')] -= 1
                        l += 1
                    # else:
                    #     arr[ord(s[l]) - ord('A')] -= 1
                    #     l += 1
                                 
            arr[ord(s[r]) - ord('A')] += 1
            maxLen = max(maxLen, r - l + 1)

        return maxLen