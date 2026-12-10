class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        netProfit = 0
        l = 0

        for r in range(1, len(prices)):
            
            if prices[l] < prices[r]:
                netProfit = max(netProfit, prices[r] - prices[l])
            else:
                l = r

        return netProfit
        