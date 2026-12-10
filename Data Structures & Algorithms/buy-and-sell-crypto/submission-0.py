class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        netProfit = 0
        currProfit = 0
        l = 0
        r = 1

        while r < len(prices):
            currProfit = prices[r] - prices[l]
            netProfit = max(netProfit, currProfit)
            print(f"{l=} {r=} {currProfit=} {netProfit=}")
            
            if prices[l] <= prices[r]:
                r += 1
            else:
                l += 1

        return netProfit
        