class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        currLength = 1
        maxLength = 0
        nums.sort()

        for i in range(len(nums)):

            if nums[i - 1] + 1 != nums[i]:
                continue

            currLength += 1
            
            if nums[i - 1] + 1 != nums[i]:
                maxLength = max(maxLength, currLength)
                currLength = 1
            
        maxLength = max(maxLength, currLength)
        
        return maxLength