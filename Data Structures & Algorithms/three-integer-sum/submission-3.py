class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        nums.sort()
        sums = dict()

        for i, x in enumerate(nums):
            if i > 0 and nums[i - 1] == x:
                continue
            if x > 0:
                break
                
            seen = set()
            for j in range(i + 1, n):
                if -(x + nums[j]) in seen:
                    sums[tuple([x, nums[j], -(x + nums[j])])] = [x, nums[j], -(x + nums[j])]
                seen.add(nums[j])

        return list(sums.values())
