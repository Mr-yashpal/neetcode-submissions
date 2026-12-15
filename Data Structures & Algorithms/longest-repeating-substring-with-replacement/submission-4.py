class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        l = 0
        maxLen = 0
        arr = [0] * 26
        distC = 0 #distinct character
        distCF = 0 #distinct character frequency
        kF = 0
        r = 0
        n = len(s)

        while r < n:
            distCF = max(arr)
            kF = sum(arr) - distCF
            distC = arr.index(distCF) + ord('A')

            # print(f"")
            # print(f"{l=} {r=} {s[l]=} {s[r]=}, {kF=} = {sum(arr)=} - {distCF=} {arr.index(distCF)} {arr=}")


            if ord(s[r]) != distC:
                # print(f"    {k=} {kF=} {k <= kF=}")
                if k <= kF:
                    # while ord(s[l]) == distC:
                    arr[ord(s[l]) - ord('A')] -= 1
                    l += 1
                    continue
                    # else:
                    #     arr[ord(s[l]) - ord('A')] -= 1
                    #     l += 1

            arr[ord(s[r]) - ord('A')] += 1

            # arr[ord(s[r]) - ord('A')] += 1
            maxLen = max(maxLen, r - l + 1)
            r += 1
            # print(f"{l=} {r=} ")
        # else:
        #     maxLen += sum(arr) - max(arr)
            
        # print(sum(arr) - max(arr))

        return maxLen