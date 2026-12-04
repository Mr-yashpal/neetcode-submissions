class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        l = 0
        r = len(nums) - 1
        newNums = sorted(nums)
        print(f"{newNums=}")#
        while l < r:
            print(f"{newNums[l]=} {newNums[r]=} {newNums[l] + newNums[r] =}")
            if newNums[l] + newNums[r] == target:
                break
            elif newNums[l] + newNums[r] > target:
                r -= 1
            else:
                l += 1

        print(f"{l=} {r=}")
        i = nums.index(newNums[l])
        print(f"{i=}")

        if newNums[l] == newNums[r]:
            j = nums.index(newNums[r], i + 1)
        else:
            j = nums.index(newNums[r])
        print(f"{i=} {j=}")
        
        return [i, j] if i < j else [j, i]

        