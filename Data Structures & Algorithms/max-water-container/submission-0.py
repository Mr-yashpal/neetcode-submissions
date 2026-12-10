class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left = 0
        right = len(heights) - 1
        product = 1


        while left < right:
            currP = min(heights[left], heights[right]) * (right - left)
            product = max(product, currP)
            
            if heights[left] < heights[right]:
                left += 1
            else:
                right -= 1
                


        return product
