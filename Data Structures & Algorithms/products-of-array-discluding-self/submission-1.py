class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        n = len(nums)
        result = [1] * n
        temp = 1

        for i in range(1, n):
            temp *= nums[i - 1]
            result[i] = temp
        
        temp = 1

        for i in range(n - 2, -1, -1):
            temp *= nums[i + 1]
            result[i] *= temp

        return result