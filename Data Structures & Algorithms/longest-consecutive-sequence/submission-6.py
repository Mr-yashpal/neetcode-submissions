class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        maxLength = 0
        sequenceStartingNo = []

        for x in nums:
            if (x - 1) not in s and (x+1) in s:
                sequenceStartingNo.append(x)

        for x in sequenceStartingNo:
            count = 0
            while x in s:
                count += 1
                x += 1
            
            maxLength = max(maxLength, count)
        
        if maxLength == 0 and len(nums) != 0:
            return 1
        
        return maxLength