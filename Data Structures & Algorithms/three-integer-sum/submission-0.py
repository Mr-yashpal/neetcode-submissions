class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        nums.sort()
        sums = dict()
        distinctSums = []

        for i, x in enumerate(nums):
            seen = set()
            for j in range(i + 1, n):
                if -(x + nums[j]) in seen:
                    sums[frozenset([x, nums[j], -(x + nums[j])])] = [x, nums[j], -(x + nums[j])]
                seen.add(nums[j])

        [distinctSums.append(y) for x, y in sums.items()]
        
        return distinctSums
