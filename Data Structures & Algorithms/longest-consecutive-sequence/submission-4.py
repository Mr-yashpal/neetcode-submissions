class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        n = len(nums)
        if n == 0:
            return 0

        s = set(nums)
        mn = min(nums)
        mx = max(nums)
        count = 0
        maxLength = 0

        for x in range(mn, mx + 1):
            if x in s:
                count += 1
            else:
                maxLength = max(maxLength, count)
                count = 0
        maxLength = max(maxLength, count)
        
        return maxLength


        # if n == 0:
        #     return 0
            
        # currLength = 1
        # maxLength = 0
        # nums.sort()
        # print(f"{nums=}")#

        # for i in range(1, len(nums)):
        #     print(f"for -> {i=} {nums[i - 1]=} {nums[i]=}")#

        #     if nums[i - 1] == nums[i]:
        #         continue

            
        #     if nums[i - 1] + 1 != nums[i]:
        #         maxLength = max(maxLength, currLength)
        #         currLength = 0
        #         print(f"    el -> {maxLength=} {currLength=}")#
            

        #     currLength += 1
        #     print(f"if -> {currLength=}")#
            
        # maxLength = max(maxLength, currLength)

        
        # return maxLength

